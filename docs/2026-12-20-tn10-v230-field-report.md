# Consolidated TN10 `kaspad v2.3.0` Live Field Report (2026-12-20)

> **Experimental. We are just trying this.** Kaspa Testnet-10 only; tKAS has no value. This report brings together our live `2026-12-20` `v2.3.0` observations (Findings 216–235) in one place. Counter is our local TN10 `v2.3.0` node. Not Pulse's count.

## 1. Setup & Scope

- **Node & OS:** Synced local Windows 11 Pro `kaspad v2.3.0` TN10 node (`C:\Users\Fermi\...`, UTXO index enabled, `vDAA ~654,180,000–654,242,600`).
- **Build & verification tooling:** Linux box with SilverScript `silverc` (`v0.1.0`), Node.js `v24`, and `kaspa-wasm`.
- **Network:** Kaspa Testnet-10 (`testnet-10`) only. Mainnet was never touched.
- **Evidence grading:** **A** = directly observed live on our synced TN10 `v2.3.0` node; **B** = derived/interpolated from live measurements; **C** = unverified / out of scope (e.g. mainnet behavior or production audits).

## 2. Verified `v2.3.0` Protocol Limits & Consensus Matrix (Evidence A)

| Property | Verified live `v2.3.0` observation | Finding |
| --- | --- | --- |
| Exact tx payload / transient-mass cliff | **`249,736 B` accepted** (`nodeMass 500,000`) vs **`249,737 B` rejected** (`transient mass 1,000,004 > 1,000,000`) | [219](FINDINGS.md), [232](FINDINGS.md) |
| Exact P2SH redeem-script byte cliff | **`249,675 B` accepted** (`nodeMass 500,000`) vs **`249,676 B` rejected** (`transient mass 1,000,004 > 1,000,000`) | [231](FINDINGS.md) |
| Legacy script push / op limits | **No `520 B` `MAX_SCRIPT_ELEMENT_SIZE`** (`249,668 B` single inner push confirmed) and **no `201`-op `MAX_OPS_PER_SCRIPT`** (`2,000 x OP_NOP` confirmed at `cb = 100`) | [231](FINDINGS.md) |
| `tx.version = 1` `computeBudget` formula & ceiling | Script-unit limit `9,999 + 10,000 * cb`; mass slope `+100` per `cb` (`nodeMass = 626 + 100 * cb` for 1-in/1-out P2PK); ceiling **`4,993` confirmed** (`nodeMass 499,926`, `203 ms`) vs **`4,994` rejected** (`500,026 > 500,000`) | [231](FINDINGS.md) |
| KIP-9 storage mass | Capped at `500,000` (e.g. 1-in -> `100 x 1.0 tKAS` outputs rejected at `1,000,019 > 500,000`; chunking to `40 x 1.0 tKAS` confirms) | [216](FINDINGS.md), [234](FINDINGS.md) |
| Unconfirmed mempool chain depth | **`1,000 / 1,000`** consecutive unconfirmed child txs accepted in `450 ms` (`2,222.2 tx/s`, `0` rejects) and confirmed end-to-end in `284.4 s` (`3.52` serial tx/s) | [222](FINDINGS.md), [227](FINDINGS.md) |
| Mempool conflict & orphan policy | Strict first-seen (no RBF); wRPC orphan submission rejected (`0/120`) | [222](FINDINGS.md) |
| Mempool RPC visibility on `v2.3.0` | `getServerInfo()` omits `mempoolSize` and `getMempoolEntries()` returned `0` at every checkpoint and mid-burst even while RPC confirmed mempool residency; **single-txid `getMempoolEntry` still returns `found: true` mid-burst** | [222](FINDINGS.md), [227](FINDINGS.md), [229](FINDINGS.md) |
| Covenant `tx.version` & genesis enforcement | Stateless P2SH introspection without `covenantId` confirms under `tx.version = 0` (`842 ms`); forged `CovenantBinding` (`0x11*32`) rejected (`do not correspond to the expected genesis hashing`); active `covenantId` spend under `tx.version = 0` rejected (`script ran, but verification failed`) | [235](FINDINGS.md) |

## 3. Congestion, Fee-Market Separation & Endurance Telemetry (Evidence A)

| Test | Verified live `v2.3.0` outcome | Finding |
| --- | --- | --- |
| `450 x 16 KB` congestion wave | `172.6 tx/s`, fees lifted `+41.6%` normal / `+74.9%` priority; `1x/2x/5x/20x` & `9.5 KB` `KOC2` probes confirmed | [217](FINDINGS.md) |
| Sharp `64 KB` burst + 5-min sustained + combined `80 KB` bursts | `13,739` txs / `899.77 MB` total (`554.13 MB` sustained); real fee-tier priority separation achieved; `squarePlan` bump 2 delivered **`9.1x–58.1x` faster** covenant confirmation under combined saturation | [220](FINDINGS.md), [221](FINDINGS.md) |
| Multi-cycle `64 KB` + `180 KB` endurance soak | `6,211` txs / `430.10 MB`, priority fee `+487.3%` to `587.30 sompi/g`; flat `kaspad` RAM (`< 1%` delta), zero handle leaks, flat disk | [224](FINDINGS.md) |
| Hardened `sixpack.wtf/1984/congestion-fee.mjs` | Patched fallback to `getFeeEstimate()` when `mempoolSize` is omitted (`19/19` unit tests pass); proved live during `180 x 64 KB` burst (`11.25 MB`, `0` errs): `squarePlan` flagged `congested = true` (`fee_estimate`) on `6/9` samples and escalated `8,700 -> 10,780` sompi/g | [229](FINDINGS.md) |

## 4. Live Covenant Suites, Hardening Fixes & Composability (Evidence A)

| Contract / Suite | Verified live `v2.3.0` outcome | Finding |
| --- | --- | --- |
| `pow-rail` `seal_escrow.sil` & `seal_escrow_hardened.sil` (`264 B`) | Re-verified 2-in/1-out satisfaction exploit on original `seal_escrow.sil` (`266 ms`); hardened `seal_escrow_hardened.sil` (`tx.outputs[this.activeInputIndex]`) rejected the exploit on-chain while confirming honest batch releases. Scaled batch settlements across `N = 5, 10, 20, 40` up to exact live ceiling **`N_max = 255` confirmed** (`nodeMass 495,642`, `329 ms`, `nodeMass(N) = 1,707 + 1,937 * N`), with `N = 256` rejected by script verification and `N = 262` hitting `compute mass 509,201 > 500,000` | [223](FINDINGS.md), [225](FINDINGS.md), [234](FINDINGS.md) |
| `pow-rail` `seal_escrow_koc2.sil` (`256 B`) & `kaspa-ots-note` `KOC2` | Anchored `KOC2` payloads up to `249,000 B` (`4/4` `getBlocks` byte-for-byte + SHA-256 + Schnorr PASS). Proved atomic covenant + large `KOC2` settlement for **`65,536 B`** (`323 ms`, `nodeMass 132,542`) and **`200,000 B`** (`1,102 ms`, `nodeMass 401,470`) with 100% `getBlocks` round-trip verification, plus stateful `covenantId` `promise-pass.sil` `claim()` + `65,536 B` `KOC2` (`310 ms`) | [232](FINDINGS.md), [235](FINDINGS.md) |
| `kas-vault-lab` oracle `datasig` & bearer suite | Full live lifecycles for `clock-probe.sil`, `clock.sil` (early-spend rejected, mature spend confirmed after `25` DAA), `vault.sil` (`12,493 B`, `3/3` negative oracle rejections, `mint`, `move`, `repay/burn`, `withdraw`, underwater `liquidate`), `peg.sil` (`9,369 B`, full genesis-to-withdraw lifecycle), and `promise-pass.sil` (`669 B`, `7/7` adversarial `pass` rejections + honest `pass` + `5/5` adversarial `claim` rejections + honest `claim`) | [218](FINDINGS.md), [226](FINDINGS.md), [233](FINDINGS.md) |
| `sixpack.wtf` `KCC-20` fan-in & `AmmPool.sil` (`281 B`) | Diagnosed earlier `N >= 4` rejection to hardcoded `MAX_DELEGATES = 2` in `kcc20.ag`; proved higher-fan-in SilverScript variants live for `N = 4, 5, 6, 8`, `8 -> 1`, `10 -> 2`, and `9 -> 9` on a `10,397 B` script (`nodeMass 193,482`). `AmmPool.sil` passed `5/5` adversarial rejections, `3/3` honest swaps (including mid-`64 KB`-burst swap using hardened `squarePlan` in `374 ms`), and clean LP `close()` reclaiming `100%` of reserves | [218](FINDINGS.md), [228](FINDINGS.md), [230](FINDINGS.md) |

## 5. Practical `v2.3.0` / SDK Catches Documented Today

1. **`tx.version = 1` P2PK fee sponsors** must set `sigOpCount: 0` and `computeBudget >= 10` (because script-unit limit is `9,999 + 10,000 * cb`).
2. **`kaspa-wasm` `CovenantBinding` handle consumption:** passing a `CovenantBinding` instance to `TransactionOutput` consumes the handle; reusing it silently drops `output.covenant`. Always construct a fresh `CovenantBinding` per tx attempt.
3. **Mempool-gated fee helpers:** any tool that gates congestion mode solely on `getServerInfo().mempoolSize` or `getMempoolEntries()` stays blind on `v2.3.0`; fall back to `getFeeEstimate()` and use single-txid `getMempoolEntry` when checking residency of a known txid.

## 6. Complete List of `2026-12-20` Commits Across Our Repos

### `STP-KAS/tn-master`
- [`a589a40`](https://github.com/STP-KAS/tn-master/commit/a589a407c0d794a4499a3d91abef290a03dc5f57) — Findings 205–207: live `pow-rail` `seal_escrow`, 2-in/1-out exploit, races, and pruning cutoff (v2.1.0)
- [`8bd1a79`](https://github.com/STP-KAS/tn-master/commit/8bd1a79b81c6a99a97c54d492be533e4b1ce8d53) — Findings 208–209: independent OTS review & live `KOC2`-scale benchmark (v2.1.0)
- [`581c6c0`](https://github.com/STP-KAS/tn-master/commit/581c6c02620fa0a8090858c3cd0c62884d134e20) — Findings 210–211: `sixpack.wtf` `congestion-fee.mjs` audit & 3-endpoint fee-oracle waves (v2.1.0)
- [`c85d9ea`](https://github.com/STP-KAS/tn-master/commit/c85d9ea7419b6ab8753be0a7658d43772e1a3552) — Findings 212–213: live `kas-vault-lab` covenant lifecycles & adversarial audit (v2.1.0)
- [`8a8ef4e`](https://github.com/STP-KAS/tn-master/commit/8a8ef4ecd8943546b6e59894526b2581790165f6) — Findings 214–215: live `KCC-20` `borrowedReceive` & `AuthorityMint` lifecycle (v2.1.0)
- [`a79b037`](https://github.com/STP-KAS/tn-master/commit/a79b037e6d1702c24668433bba69740fd3c20be8) — Findings 216–218: local `v2.3.0` transient mass, congestion wave, fee tiers, and live covenants
- [`2247131`](https://github.com/STP-KAS/tn-master/commit/22471314aee4028084b919483f224c9e7aa07a0f) — Findings 219–221: `v2.3.0` exact upper mass cliff, 5-min sustained saturation, and combined covenant latencies
- [`2d0e2ec`](https://github.com/STP-KAS/tn-master/commit/2d0e2ec8db013069cc0366712415293878605ed4) — Findings 222–224: `v2.3.0` mempool limits, `pow-rail` re-check, and endurance resource telemetry
- [`3c53c69`](https://github.com/STP-KAS/tn-master/commit/3c53c697d511b8b7537bacff27699a827c1ceb1d) — Findings 225–227: hardened `seal_escrow`, `v2.3.0` oracle covenants, 1,000-tx chain & mempool proof
- [`b70a92f`](https://github.com/STP-KAS/tn-master/commit/b70a92f6099ff25467967bdba66a49f58d494607) — Findings 228–230: `v2.3.0` `KCC-20` fan-in, hardened fee-helper burst, and `AmmPool` covenant proof
- [`82ece6b`](https://github.com/STP-KAS/tn-master/commit/82ece6b8538ccc34eee9ad9af9c84a406a18f73f) — Findings 231–233: `v2.3.0` script/budget cliffs, `KOC2` large-payload, and `promise-pass.sil`
- *(This commit)* — Findings 234–235 & this consolidated `2026-12-20` `v2.3.0` live field report

### `STP-KAS/pow-rail`
- [`48e727b`](https://github.com/STP-KAS/pow-rail/commit/48e727be995121824275d510720031296afa9e7c) — Live TN10 `seal_escrow.sil`, 2-in/1-out exploit, and pruning probe
- [`1cd3469`](https://github.com/STP-KAS/pow-rail/commit/1cd3469e633dd793606d366bc78d52c2695b1534) — TN10 `v2.3.0` live re-verification report for `seal_escrow.sil`
- [`5e1c073`](https://github.com/STP-KAS/pow-rail/commit/5e1c0735b7614b3fe7711d4d1bfb73c0611953ac) — Add `seal_escrow_hardened.sil` and live `v2.3.0` proof
- [`70b218f`](https://github.com/STP-KAS/pow-rail/commit/70b218f94275ba44969b2188831f80d71f2cba69) — Add `seal_escrow_hardened.sil` batch scaling (`N_max = 255`), `seal_escrow_koc2.sil`, and `KOC2` composability proof

### `STP-KAS/kas-vault-lab`
- [`f19a60a`](https://github.com/STP-KAS/kas-vault-lab/commit/f19a60a1d96e3c4cb9920e0859a59de14b9099c2) — Live public TN10 `v2.1.0` covenant execution and adversarial audit
- [`074dd7a`](https://github.com/STP-KAS/kas-vault-lab/commit/074dd7a055a1c82aeece2248b1fc54ccc080b169) — Live TN10 `v2.3.0` covenant execution under active congestion
- [`119141e`](https://github.com/STP-KAS/kas-vault-lab/commit/119141e1c6f939b18dcfd3c11e3a7cb2b145214d) — TN10 `v2.3.0` covenant latency report under combined saturation
- [`9fb5156`](https://github.com/STP-KAS/kas-vault-lab/commit/9fb5156ad60cf2af46e5007d4e1877608db819bf) — Live TN10 `v2.3.0` oracle `datasig` `vault`/`peg`/`clock` lifecycle report
- [`4289171`](https://github.com/STP-KAS/kas-vault-lab/commit/4289171bb545b8840e91cc38221afba95387ff53) — TN10 `v2.3.0` honest & adversarial `promise-pass.sil` verification

### `STP-KAS/sixpack.wtf`
- [`c23c6ca`](https://github.com/STP-KAS/sixpack.wtf/commit/c23c6ca61b2fc7b40a1dda6c881e4d2681ea1b0e) — Audit report for `1984/congestion-fee.mjs` and multi-endpoint fee oracle
- [`53cda0a`](https://github.com/STP-KAS/sixpack.wtf/commit/53cda0a1cc98cd06852dd14d818eb8f8887f346a) — Live `v2.1.0` `KCC-20` `borrowedReceive` and `AuthorityMint` report
- [`cd94097`](https://github.com/STP-KAS/sixpack.wtf/commit/cd940970b4b229cf40effe442a88b5335f9e5169) — Live `v2.3.0` `congestion-fee`, `dex-pool`, and `KCC-20` stress report
- [`aad81ac`](https://github.com/STP-KAS/sixpack.wtf/commit/aad81acf81489a5f515c80322331e65f6e083eb3) — `v2.3.0` 5-min sustained saturation, `congestion-fee`, and multi-input `KCC-20` report
- [`9bf554f`](https://github.com/STP-KAS/sixpack.wtf/commit/9bf554f8118d7dedf6e542aa91c25cca7cbc9781) — Harden `congestion-fee` for `v2.3.0` omitted `mempoolSize`, add `AmmPool.sil` and live `v2.3.0` report

### `STP-KAS/kaspa-ots-note`
- [`9aff30e`](https://github.com/STP-KAS/kaspa-ots-note/commit/9aff30e598d731c9081796d2f07e08e13e73f76a) — Findings 27–28: independent OTS review & live `KOC2`-scale tests
- [`be44cc9`](https://github.com/STP-KAS/kaspa-ots-note/commit/be44cc9848c1486c107fd478323def521aa7bd92) — TN10 `v2.3.0` `KOC2` large-payload anchoring report & payload helper

### `STP-KAS/kaspa-master-file`
- Receipts: [`0c45dfc`](https://github.com/STP-KAS/kaspa-master-file/commit/0c45dfcfa5bfc3a3bb743517b7976074234e84cd), [`c97bdd6`](https://github.com/STP-KAS/kaspa-master-file/commit/c97bdd6062413941cbda294d53babcaac4fdfcf9), [`f47dad7`](https://github.com/STP-KAS/kaspa-master-file/commit/f47dad7c5bd76aee9a686397ef12ab140df2e5d5), [`4ded34e`](https://github.com/STP-KAS/kaspa-master-file/commit/4ded34e0abca4a6d6a5c879f4085775df8aacd91), [`5306017`](https://github.com/STP-KAS/kaspa-master-file/commit/5306017ff29a28a9b2f287910765bf47965b69c7), [`418e5f7`](https://github.com/STP-KAS/kaspa-master-file/commit/418e5f7bcad6579db914f7c821d6b6ebe20d2abd) (plus final capstone receipt appended after this commit)

## 7. Honest Caveats & Open Items

- **Single-node local TN10 observation (Evidence A for this node, C for mainnet/multi-node):** All `v2.3.0` runs targeted one synced local Windows 11 Pro `kaspad v2.3.0` TN10 node; multi-node propagation under `200–249 KB` payloads was not measured here.
- **`N = 256` script-verification boundary:** In `seal_escrow_hardened.sil` batch scaling, `N = 255` confirmed (`nodeMass 495,642`) while `N = 256` failed script verification (`false stack entry at end of script execution`) two escrows below the `500,000` compute-mass ceiling; tracing whether that `256` boundary lives in SilverScript's compiled bytecode or the VM's index encoding remains open.
- **Contract-enforced / probe dust:** Sealed `vault`/`peg` (`0.2 tKAS` each), `clock` (`0.5 tKAS` each), and 6 rejected over-limit P2SH script-cliff probes (`0.30 tKAS`) left small unspendable dust UTXOs on TN10 by design; all ephemeral P2PK keys and all Sprint 12 contract addresses were swept to `0.0000 tKAS`.
- **Untouched reference files:** `pow-rail/code/covenant/seal_escrow.sil`, `sixpack.wtf/1984/covenant/kcc20.ag`, and `kaspa-ots-note/sim/pack.mjs` were deliberately kept untouched to preserve reproducibility of earlier runs.
