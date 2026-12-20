# TN10 `v2.3.0` Live Practice Sprint: Hardened `seal_escrow`, Oracle `datasig` Covenants, and 1,000-Tx Chain / Zero-Delay Mempool Probe (2026-12-20)

- **Evidence level:** A (live on-chain Testnet-10 `kaspad v2.3.0` execution on a local synced Windows 11 Pro node with UTXO index, `vDAA ~654,207,319`)
- **Counter:** Not Pulse's count

## Track 1 — Hardened `pow-rail` `seal_escrow_hardened.sil` (Finding 225)

Binding each escrow input to `tx.outputs[this.activeInputIndex]` (`264 B` compiled bytecode) closed the 2-in/1-out satisfaction exploit live on `v2.3.0` without breaking batching:
- **Normal sponsored release** (1 escrow + 1 sponsor -> buyer payout at out 0 + change at out 1): **CONFIRMED** in `764 ms` (`wasmMass 3,753`).
- **2-in/1-out satisfaction exploit** (2 hardened escrows sharing out 0 + thief drain at out 1): **REJECTED ON-CHAIN** (`script ran, but verification failed`, `wasmMass 9,476`).
- **Honest 2-in/2-out batch release** (same 2 live hardened escrows paying buyer at out 0 and seller at out 1 + sponsor change at out 2): **CONFIRMED** in `656 ms` (`wasmMass 9,476`).

## Track 2 — Full Live Oracle `datasig` Lifecycles + `clock.sil` (Finding 226)

- **`clock-probe.sil` (`795 B`) & `clock.sil` (`236 B`), `WAIT = 25` DAA:** Both rejected early spends (`transaction input #0 is not finalized`) and confirmed mature spends after 25 DAA (`328 ms` and `545 ms`, `cb=25`, `wasmMass 62,566`).
- **`vault.sil` (`12,493 B`) Lineage A:** `genesis` (`437 ms`) -> `seal` (`cb=20`, `324 ms`) -> **3/3 negative oracle tests REJECTED at `cb=35`** (wrong oracle pubkey, expired window, corrupted 64-byte `datasig`) -> `mint` (`cb=35`, `212 ms`, `wasmMass 203,180`) -> 2-input `vaultMove + noteMove` (`cb=25`, `981 ms`, `wasmMass 181,177`) -> 2-input `vaultRepay + noteBurn` (`cb=25`, `438 ms`, `wasmMass 26,417`) -> `withdraw` down to `DUST` (`cb=29`, `323 ms`, `2.8 tKAS` reclaimed).
- **`vault.sil` (`12,493 B`) Lineage B (Liquidation):** `genesis` (`329 ms`) -> `seal` (`cb=20`, `330 ms`) -> `mint` (`cb=35`, `430 ms`) -> 2-input `vaultLiquidate + noteLiquidate` with underwater oracle price (`cb=30`, `542 ms`, `wasmMass 77,765`, `2.625 tKAS` seized, `0.375 tKAS` left).
- **`peg.sil` (`9,369 B`):** `genesis` (`108 ms`) -> `seal` (`cb=20`, `329 ms`) -> `refreshSolo` (`cb=25`, `875 ms`) -> `mint` (`cb=32`, `228 ms`, `wasmMass 203,069`) -> 2-input `refreshVault + refreshNote` (`cb=25`, `435 ms`, `wasmMass 180,325`) -> 2-input `vaultRedeem + noteRedeem` (`cb=25`, `773 ms`, `wasmMass 46,992`, `1.0 tKAS` + `0.2 tKAS` carrier paid, `2.0 tKAS` left) -> `withdraw` down to `DUST` (`cb=25`, `770 ms`, `1.8 tKAS` reclaimed).
- **`v2.3.0` `tx.version == 1` detail:** P2PK sponsor inputs in `version: 1` transactions require `sigOpCount: 0` and `computeBudget >= 10` (`OP_CHECKSIG` consumes `100,000` script units vs the `9,999` free tier).

## Track 3 — `1,000`-Tx Unconfirmed Chain Depth & Zero-Delay Mid-Burst `getMempoolEntries` (Finding 227)

- **Linear unconfirmed chain (`1,000` deep):** `1,000 / 1,000` consecutive unconfirmed child transactions accepted in `450 ms` (`2,222.2 tx/s`, `0` rejections) and all `1,000` confirmed on-chain in `284.4 s` (`284,413 ms`, ~`3.52` serial chained tx/s at 10 BPS).
- **Definitive `getMempoolEntries` proof:**
  - Sampled mid-chain at `N = 50` (`3 ms` RTT), `N = 200` (`2 ms`), `N = 500` (`5 ms`), `N = 1,000` (`8 ms`), and during active chain drain (`elapsedSec = 247, 262, 277`): **`total: 0, txPool: 0, orphanPool: 0`** on every call — even at the exact moment a concurrent spend of a mid-chain UTXO was rejected with `already spent by transaction ... in the mempool`.
  - Sampled with zero delay (`+10, +60, +150, +400, +1000 ms`, and post-burst) during a parallel **`200 × 64 KB` burst (`12.8 MB`)**: `200 / 200` accepted in `1,774 ms` (`112.7 tx/s`, `0` rejections), lifting `getFeeEstimate()` to **`168.96` normal (`+69.0%`)** and **`279.62` priority (`+179.6%`)**, while `getMempoolEntries` remained **`0`** across all samples (`serverInfo.mempoolSize` also omitted).

## Sweep & cleanup

All 11 ephemeral P2PK roles were swept cleanly to `0.0000 tKAS` remaining, and all temporary files and key files were removed from both machines.
