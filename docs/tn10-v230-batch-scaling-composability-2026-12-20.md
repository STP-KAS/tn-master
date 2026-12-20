# TN10 `v2.3.0` Escrow Batch Scaling (`N_max = 255`), `KOC2` Composability & `tx.version` / Genesis Security Matrix (2026-12-20)

- **Evidence:** A (live execution on synced local Kaspa Testnet-10 `kaspad v2.3.0`, `vDAA ~654,242,600`)
- **Counter:** Local TN10 `v2.3.0` node. Not Pulse's count.
- **Setup:** Local synced Windows 11 Pro `kaspad v2.3.0` TN10 node (`C:\Users\Fermi\...`) with UTXO index; SilverScript `silverc` (`v0.1.0`) on Linux box. TN10 only; tKAS has no value.

## Track 1 — `pow-rail` `seal_escrow_hardened.sil` (`264 B`) Batch Scaling to Exact `N_max`

Settling `N` hardened escrows (`1.0 tKAS` each, `1,000`-sompi deduct, 81-byte `pow-rail/seal` v1 payload) in one sponsored `tx.version = 1` transaction (`sigOpCount = 0`, `computeBudget = 11` per escrow input, `computeBudget = 10` on sponsor):

| `N` | Result | `wasmMass` | `v2.3.0 nodeMass` | Fee paid (sompi) | Confirm (ms) / Error |
| ---: | --- | ---: | ---: | ---: | --- |
| `5` | CONFIRMED | `48,787` | `11,392` | `1,159,200` | `165 ms` |
| `10` | CONFIRMED | `95,757` | `21,077` | `2,127,700` | `320 ms` |
| `20` | CONFIRMED | `183,869` | `40,447` | `4,064,700` | `785 ms` |
| `40` | CONFIRMED | `333,463` | `79,187` | `7,938,700` | `642 ms` |
| `148` (probe) | fits mass | `134,151` | `288,383` | — | binary-search probe |
| `202` (probe) | fits mass | `182,812` | `392,981` | — | binary-search probe |
| `229` (probe) | fits mass | `207,154` | `445,280` | — | binary-search probe |
| `243` (probe) | fits mass | `219,777` | `472,398` | — | binary-search probe |
| `250` (probe) | fits mass | `226,090` | `485,957` | — | binary-search probe |
| `253` (probe) | fits mass | `228,798` | `491,768` | — | binary-search probe |
| **`255` (`N_max`)** | **CONFIRMED** | `230,607` | **`495,642`** | `49,584,200` | **`329 ms`** |
| **`256` (`N_max + 1`)** | **REJECTED** | `231,508` | `497,579` (proj.) | — | `failed to verify the signature script: false stack entry at end of script execution` |
| **`262` (mass cliff)** | **REJECTED** | — | **`509,201`** | — | `transaction compute mass of 509201 is larger than max allowed size of 500000` |

- **Exact linear mass model:** `nodeMass(N) = 1,707 + 1,937 * N` (`escrowBudget = 11`).
- **Practical funding catch (KIP-9):** Funding `100 x 1.0 tKAS` escrows from 1 input failed KIP-9 (`storage mass of 1000019 > 500000`); chunking funding into `40 x 1.0 tKAS` outputs per tx confirmed cleanly.
- All `7` remaining escrows from the `262`-escrow pool were settled (`484 ms`), leaving `0` escrows behind.

## Track 2A — Covenant + Large `KOC2` Payload Atomic Composability

1. **`seal_escrow_hardened.sil` (`264 B`) + `65,536 B` `KOC2`:** **REJECTED** on-chain (`script ran, but verification failed`), proving `require(OpTxPayloadLen() == 81)` strictly blocks oversized payloads.
2. **`seal_escrow_koc2.sil` (`256 B`) + `65,536 B` signed `KOC2` receipt:** **CONFIRMED** (`tx.version = 1`, `escrowBudget = 11`, `nodeMass = 132,542`, `fee = 13,274,200` sompi, `323 ms`). Fetched back via `getBlocks` and verified **byte-for-byte**, **SHA-256**, and **Schnorr signature** (`PASS`).
3. **`seal_escrow_koc2.sil` (`256 B`) + `200,000 B` signed `KOC2` receipt:** **CONFIRMED** (`tx.version = 1`, `escrowBudget = 11`, `nodeMass = 401,470`, `fee = 40,167,000` sompi, `1,102 ms`). Fetched back via `getBlocks` and verified **byte-for-byte**, **SHA-256**, and **Schnorr signature** (`PASS`).
4. **Stateful `covenantId` (`promise-pass.sil` `669 B` `claim()`) + `65,536 B` signed `KOC2` receipt:** **CONFIRMED** (`tx.version = 1`, `budget = 40`, `fee = 13,350,600` sompi, `310 ms`).

## Track 2B — `v2.3.0` Covenant `tx.version` & Genesis Security Matrix

| Case | Result | Exact `v2.3.0` behavior / error |
| --- | --- | --- |
| 2B-1: Spend valid `seal_escrow_hardened` UTXO (no `covenantId`) with `tx.version = 0` | **ACCEPTED & CONFIRMED** | `nodeMass = 3,540`, `fee = 374,000` sompi, `842 ms`. Stateless P2SH introspection scripts without `covenantId` still execute under `tx.version = 0`. |
| 2B-2: Attach forged `CovenantBinding` (`covenantId = 0x11 * 32`, `authorizingInput = 0`) to plain P2PK output without genesis hashing | **REJECTED** | `covenants error: input #0 and outputs with covenant id [0x11*32] do not correspond to the expected genesis hashing` |
| 2B-3: Spend active `covenantId` UTXO (`promise-pass.sil` genesis, `669 B`, confirmed `935 ms`) with `tx.version = 0` | **REJECTED** | `failed to verify the signature script: script ran, but verification failed` (then cleanly claimed under `tx.version = 1` in `310 ms`) |

## Sweep & Cleanup

`0` UTXOs / `0.0000 tKAS` remaining across all 7 ephemeral keys and all 4 contract addresses. All temporary directories, archives, and key files removed.
