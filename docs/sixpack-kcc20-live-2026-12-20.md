# Live Public TN10 (v2.1.0) `sixpack.wtf` KCC-20 `borrowedReceive` & `AuthorityMint` Lifecycle (20 Dec 2026)

This is not a neuron clock and it does not arm a storm. Hosts are not named. Not Kaspa Dollar.
All private keys, wallet addresses, hostnames, IPs, ports, covenant IDs, and txids are omitted.

## Environment
- Two independent public TN10 `rusty-kaspa` **v2.1.0** wRPC nodes (synced, UTXO-indexed).
- Precompiled `KCC20AuthorityMint` `sil_abi` bytecode from `sixpack.wtf/1984/covenant/poc/artifact.json` (`AuthorityMint` `900 B`, `KCC20` `4,031 B`) + `1984/kcc20.mjs` (**10/10** unit tests passed in `77.3 ms`).
- Counter is the two public TN10 v2.1.0 wRPC nodes. Not Pulse's count.

## Verified Results (Evidence A)

### 1. `KCC20` Unbroadcast `borrowedReceive` Schemes `0x01`, `0x02`, and Two-Link `0x03`
- **Scheme `0x01` (amount threshold = `50`):** `delta = 50` rejected on-chain and in `1984/kcc20.mjs`; `delta = 51` accepted (`mass 74,300`, `768 ms`, cross-node delta `0 ms`, `kcc20.mjs` `PASS`).
- **Scheme `0x02` (Schnorr borrow guard):** wrong signer rejected on-chain and in `1984/kcc20.mjs`; valid Schnorr sig (`delta = 40`) accepted (`mass 74,295`, `182 ms`, delta `0 ms`, `kcc20.mjs` `PASS`).
- **Two-Link Scheme `0x03` (BLAKE3 hash-chain):**
  - Link 1 (`delta = 25`) accepted (`mass 74,295`, `770 ms`, delta `0 ms`, `kcc20.mjs` `PASS`).
  - Replay of Link 1 against the updated `guard1` UTXO rejected on-chain and in `1984/kcc20.mjs`.
  - Link 2 (`delta = 30`, revealing terminal `guard2 = 0x00..00`) accepted (`mass 74,295`, `772 ms`, delta `587 ms`, `kcc20.mjs` `PASS`).

### 2. `authority_mint.ag` (`AuthorityMint`, `900 B`) Lifecycle & Zero-Key Brick
- Full lifecycle accepted live on public TN10 `v2.1.0`: genesis (`767 ms`) → wrong-signer `mint` rejected → 4× `mint` (`mass 78,339–78,377`) → `rotate` (`mass 38,300`, `767 ms`) → old-key `mint` rejected → new-key `mint` (`78,305`) → `renounce` (`live: 1 -> 0`, `mass 38,260`, `768 ms`) → post-renounce `mint` and `rotate` both rejected.
- **Live zero-key brick proof:** on a separate `AuthorityMint` UTXO, `rotate(0x00..00)` was **ACCEPTED on-chain** (`mass 38,300`, `776 ms`, delta `0 ms`), leaving `live == 1` while permanently bricking the minter because `authority_mint.ag` lacks a non-zero pubkey check in `rotate()`.

## Companion
- `STP-KAS/sixpack.wtf`: [`REPORT-1984-kcc20-live-2026-12-20.md`](https://github.com/STP-KAS/sixpack.wtf/blob/main/REPORT-1984-kcc20-live-2026-12-20.md)
