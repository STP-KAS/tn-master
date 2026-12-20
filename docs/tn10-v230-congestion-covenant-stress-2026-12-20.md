# Live Local TN10 (v2.3.0) Congestion, Transient Mass & Covenant Competition Stress Run (20 Dec 2026)

This is not a neuron clock and it does not arm a storm. Hosts are not named. Not Kaspa Dollar.
All private keys, wallet addresses, hostnames, IPs, ports, covenant IDs, and txids are omitted.

## Environment
- Single local Testnet-10 `rusty-kaspa` **v2.3.0** wRPC node running on Windows 11 Pro (synced, UTXO-indexed, `virtualDaaScore` ~`654,162,052`). Public paths referenced as `C:\Users\Fermi\...`.
- Ephemeral Testnet-10 working bankroll funded on v2.3.0, pre-split into `222` spammer UTXOs + `33` bank UTXOs, and swept **100%** back at the end (`0` UTXOs, `0.0000 tKAS` remaining across all 6 ephemeral roles).
- Counter is our local TN10 v2.3.0 wRPC node. Not Pulse's count.

## Key Verified Results (Evidence A)

### 1. v2.3.0 Transient Mass Headroom vs KIP-9 Storage Mass Cap
- Probed standard P2PK (`0 B`) through `205 KB` (`205,000 B`) payload transactions with 1-sompi fee-floor probes followed by live confirmations:
  - `0 B`: `wasmMass = 1,690`, v2.3.0 `nodeMass = 1,624` (`reqFee = 162,400 sompi`), confirmed in `473 ms`.
  - `10 KB` (`10,240 B`): `wasmMass = 22,170`, `nodeMass = 21,008` (`2,100,800`), `311 ms`.
  - `25 KB` (`25,600 B`): `wasmMass = 52,890`, `nodeMass = 51,728` (`5,172,800`), `469 ms`.
  - `50 KB` (`51,200 B`): `wasmMass = 104,090`, `nodeMass = 102,928` (`10,292,800`), `155 ms` (exceeds v2.1.0's `100,000` cap).
  - `75 KB` (`76,800 B`): `wasmMass = 155,290`, `nodeMass = 154,128` (`15,412,800`), `624 ms`.
  - `95 KB` (`95,000 B`): `wasmMass = 191,690`, `nodeMass = 190,528` (`19,052,800`), `468 ms`.
  - `190 KB` (`190,000 B`): `wasmMass = 381,690`, `nodeMass = 380,528` (`38,052,800`), `165 ms`.
  - `205 KB` (`205,000 B`): `wasmMass = 411,690`, `nodeMass = 410,528` (`41,052,800`), `163 ms` (over **4×** v2.1.0's `100,000` tx mass ceiling).
- **KIP-9 storage mass cap unchanged at `500,000`:** a 54-output `1.0 tKAS` fanout was rejected with `transaction storage mass of 550235 is larger than max allowed size of 500000`; splitting at `<= 23` outputs per fanout tx cleared cleanly.
- **Operational wRPC note:** `getBalanceByAddress` succeeded in `~265 ms` on a high-UTXO mining address (`~3.05M tKAS`), whereas `getUtxosByAddresses` on that same high-UTXO address disconnected the wRPC socket due to frame size.

### 2. Sustained Multi-Block Congestion Wave, Fee-Estimate Lift & Competing Fee Tiers
- Fired **`450 × 16 KB`** payload transactions (`7.37 MB` payload, `0` errors) in `2,607 ms` (`~172.6 tx/s`), followed by **`1,545 × 16 KB`** continuous background drizzle transactions (`25.3 MB` payload) throughout Phase 3 (`1,995 × 16 KB` = `~32.7 MB` total).
- **Fee-estimate lift observed on v2.3.0:** baseline `normal = 100`, `priority = 100` lifted to **`peakNormal = 141.65`** (`+41.6%`) and **`peakPriority = 174.95`** (`+74.9%`) across 29 oracle samples, while instantaneous `getServerInfo.mempoolSize` drained to `0` between `250 ms` polls as 10 BPS blocks digested the wave.
- `sixpack.wtf` `1984/congestion-fee.mjs` (`quoteFromEstimate`, `agreeNodes`, `squarePlan`) tracked the live v2.3.0 lift cleanly: `squarePlan(agreed, 0)` peaked at `12,324 sompi/g` and `squarePlan(agreed, 2)` at `27,729 sompi/g`.
- **Competing fee tiers (`2 KB` payload, 3 rounds × `1×`/`2×`/`5×`/`20×` = 12 txs):**
  - Round 1 (`baseRate 141`): `1× 319 ms`, `2× 631 ms`, `5× 319 ms`, `20× 318 ms`.
  - Round 2 (`baseRate 140`): `1× 310 ms`, `2× 156 ms`, `5× 156 ms`, `20× 155 ms`.
  - Round 3 (`baseRate 126`): `1× 951 ms`, `2× 951 ms`, `5× 951 ms`, `20× 950 ms`.
- **`kaspa-ots-note` KOC2-scale (`9,728 B` ≈ `9.5 KB`) `1×` vs `5×` (3 pairs = 6 txs):**
  - Pair 1: `1× 626 ms`, `5× 626 ms`; Pair 2: `1× 156 ms`, `5× 156 ms`; Pair 3: `1× 313 ms`, `5× 313 ms`.

### 3. Live Covenants Inside Active v2.3.0 Congestion (`1,545 × 16 KB` Drizzle)
- **Version-1 `computeBudget` / `sigOpCount`:** `sigOpCount: 1` REJECTED; `computeBudget: 0` and `2` REJECTED; `computeBudget: 15` ACCEPTED (matches v2.1.0).
- **`kas-vault-lab`:**
  - `promise-pass.sil` (`669 B`): genesis (`1,418 ms`) → 3-hop `pass()` (`312 / 311 / 783 ms`, `wasmMass 2,096 / 2,479 / 2,007`) → `claim()` (`483 ms`, `wasmMass 3,703`).
  - **Dual-covenant 2-in/1-out batching attack:** **REJECTED** on v2.3.0 (`failed to verify the signature script: script ran, but verification failed`); both UTXOs cleanly claimed back.
  - `vault.sil` (`12,493 B`): genesis (`1,571 ms`) → `seal()` (`computeBudget = 20`, `wasmMass 16,242`, `325 ms`) → `deposit()` (`15,759`, `470 ms`).
  - `peg.sil` (`9,369 B`): genesis (`1,103 ms`) → `seal()` (`computeBudget = 20`, `wasmMass 41,778`, `795 ms`) → `withdraw()` (`193,636`, `1,904 ms`).
- **`sixpack.wtf`:**
  - `1984/dex-pool.mjs`: `dex-pool.test.mjs` passed **12/12**; live Shorless DEX lifecycle (`registerPair`, `shorlessQuoteForPut`, `quoteBuy` = `909` cents for `10 tKAS`, `describeSwap`, `shorlessQuoteForTake`) paired with live v2.3.0 on-chain settlement priced by `congestion-fee.mjs` `squarePlan` (`rate 9,214`, `23,035,000 sompi`, confirmed in `309 ms`).
  - Argent `KCC-20` `AuthorityMint` + `borrowedReceive` (`0x01`/`0x02`/`0x03`): **18/18** lifecycle & negative-boundary steps passed on v2.3.0 under active drizzle, with 100% agreement between on-chain v2.3.0 script validation and `1984/kcc20.mjs` `borrowedReceive()`.

## Companions
- `STP-KAS/kas-vault-lab`: [`REPORT-tn10-v230-congestion-2026-12-20.md`](https://github.com/STP-KAS/kas-vault-lab/blob/main/REPORT-tn10-v230-congestion-2026-12-20.md)
- `STP-KAS/sixpack.wtf`: [`REPORT-tn10-v230-congestion-dex-kcc20-2026-12-20.md`](https://github.com/STP-KAS/sixpack.wtf/blob/main/REPORT-tn10-v230-congestion-dex-kcc20-2026-12-20.md)
