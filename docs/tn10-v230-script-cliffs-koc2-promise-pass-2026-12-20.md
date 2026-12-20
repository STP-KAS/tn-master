# TN10 `v2.3.0` Script/Budget Cliffs, Large-Payload `KOC2` Anchoring & `promise-pass.sil` Verification (20 Dec 2026)

- **Evidence level:** **A** (all live binary searches, confirmations, round-trip decodes, and on-chain rejections observed directly on a local synced Windows 11 Pro `kaspad v2.3.0` TN10 node with UTXO index, `vDAA ~654,232,004`, using `silverc` `0.1.0` and `kaspa-wasm`).
- **Counter:** Local TN10 `v2.3.0` node. Not Pulse's count.
- **Sanitization:** Hosts, IPs, ports, private keys, wallet addresses, covenant IDs, and transaction IDs are omitted.

---

## 1. Exact `v2.3.0` P2SH Redeem-Script Byte Cliff & `computeBudget` Ceiling (Finding 231)

### 1A. P2SH Redeem-Script Byte Cliff, Single Data-Push Cliff & Opcode Count

Using `tx.version = 1` 2-input spends (`[P2SH probe UTXO, P2PK sponsor UTXO] -> [change]`), we binary-searched chunked-push redeem scripts (`<= 400 B` pushes + `OP_DROP` + `OP_TRUE`), single inner data-push redeem scripts (`<push N bytes> OP_DROP OP_TRUE`), and `OP_NOP`-padded redeem scripts (`N × OP_NOP + OP_TRUE`) live on `v2.3.0`:

| Probe Class | Max Accepted Live | Min Rejected Live | Observed `v2.3.0` Limit / Error |
| --- | --- | --- | --- |
| Chunked-push P2SH redeem script | **`249,675 B`** (`nodeMass 500,000`, confirmed) | **`249,676 B`** (`transient mass 1,000,004`) | `transaction transient (storage) mass of 1000004 is larger than max allowed size of 1000000` |
| Single inner data push (`OP_PUSHDATA4`) | **`249,668 B`** (`249,675 B` redeem, `nodeMass 500,000`, confirmed) | — (bounded by same `1,000,000` transient mass cap) | **No separate `520 B` `MAX_SCRIPT_ELEMENT_SIZE` cap** on `v2.3.0` |
| `OP_NOP` count (`200, 201, 500, 2000`) | **`2,000 × OP_NOP`** (`cb = 100`, `nodeMass 13,684`, confirmed) | — (bounded by `computeBudget`, not 201 ops) | **No legacy `201`-op `MAX_OPS_PER_SCRIPT` cap** on `v2.3.0` |

Honest accounting: the `6` rejected P2SH cliff probes (`250,000`, `249,750`, `249,687`, `249,679`, `249,677`, `249,676 B`) left `6 × 0.05 tKAS = 0.30 tKAS` of unspendable P2SH probe dust on TN10; every accepted P2SH probe UTXO was spent and reclaimed.

### 1B. Exact `computeBudget` Ceiling & Mass Formula

Probing `tx.version = 1` 1-in/1-out P2PK (`sigOpCount = 0`) spends across `cb = 0..65,535` and binary-searching the exact boundary:

- **Script-unit formula:** `cb = 0` rejected with `script units exceeded the amount committed in the input: used=100000, limit=9999`. Thus `limit = 9,999 + 10,000 × computeBudget`, which explains why a single P2PK Schnorr verification (`100,000` script units) requires `computeBudget >= 10` (`limit = 109,999`).
- **Exact mass formula:** `nodeMass = 626 + 100 × computeBudget` (exact slope `+100` compute-mass units per `computeBudget` unit; e.g., `cb = 10 -> 1,626`, `cb = 100 -> 10,626`, `cb = 1,000 -> 100,626`).
- **Exact single-unit ceiling:**
  - **`computeBudget = 4,993` ACCEPTED & CONFIRMED LIVE** (`nodeMass = 499,926 <= 500,000`, `fee = 49,994,600` sompi, `203 ms`).
  - **`computeBudget = 4,994` REJECTED** (`transaction compute mass of 500026 is larger than max allowed size of 500000`).

---

## 2. Live `v2.3.0` Large-Payload `KOC2` Anchoring & Round-Trip Verification (Finding 232)

| Payload Size | `wasmMass` | `nodeMass` | Fee (sompi) | Confirm Latency | Live Node Round-Trip (`getBlocks`) |
| ---: | ---: | ---: | ---: | ---: | --- |
| `1,024 B` | `3,738` | `2,648` | `269,800` | `224 ms` | **VERIFIED** (exact bytes, SHA-256, Schnorr sig) |
| `65,536 B` | `132,762` | `131,600` | `13,165,000` | `414 ms` | **VERIFIED** (exact bytes, SHA-256, Schnorr sig) |
| `204,800 B` | `411,290` | `410,128` | `41,017,800` | `423 ms` | **VERIFIED** (exact bytes, SHA-256, Schnorr sig) |
| `249,000 B` | `499,690` | `498,528` | `49,857,800` | `1,028 ms` | **VERIFIED** (exact bytes, SHA-256, Schnorr sig) |
| `249,737 B` | `501,164` | `1,000,004` (transient) | — | Rejected | `transaction transient (storage) mass of 1000004 is larger than max allowed size of 1000000` |

---

## 3. Complete Live `v2.3.0` Verification of `promise-pass.sil` (Finding 233)

Compiled `kas-vault-lab/contracts/promise-pass.sil` (`669 B`, `LOCK = 2.0 tKAS`, `PROMISE = 1.0 tKAS`, `SURPLUS = 1.0 tKAS`):

- **Genesis:** Confirmed in `207 ms` (`wasmMass 20,286`, `fee 500,000`, `covenantId` attached).
- **Adversarial before `pass` (`7/7` rejected on-chain):** wrong signer `locker`, wrong signer `attacker`, mutated `promise` (`2×`), mutated `locker`, `0.1 tKAS` value skim, self-bearer (`nextBearer == bearer`), and zero-bearer (`0x00*32`) — all rejected with `script ran, but verification failed`.
- **Honest `pass(bearer2)`:** Confirmed in `406 ms` (`cb = 40`, `wasmMass 9,134`, `fee 1,000,000`), `covenantId` preserved.
- **Adversarial before `claim` (`5/5` rejected on-chain):** old bearer (`bearer1`), `locker`, wrong split (`0.5 / 1.5 tKAS`), redirected `surplus` to `attacker`, and redirected `promise` to `attacker` — all rejected with `script ran, but verification failed`.
- **Honest `claim()`:** Confirmed in `416 ms` (`cb = 40`, `wasmMass 9,134`, `fee 1,000,000`), paying `1.0 tKAS` to `locker` and `1.0 tKAS` to `bearer2`, spending the covenant UTXO cleanly.
- **SDK catch:** `kaspa-wasm`'s `CovenantBinding` handle is consumed on first `TransactionOutput` construction; reusing it across multiple tx builds silently yields `covenant: undefined`.

---

## 4. Sweep & Cleanup

- All 6 ephemeral P2PK roles swept back to `0.0000 tKAS` (`0` UTXOs remaining); `0.30 tKAS` unspendable P2SH dust remains from the `6` rejected over-limit cliff probes in Track 1A.
- All remote temp directories, archives, and key files were deleted (`Test-Path = False`).
