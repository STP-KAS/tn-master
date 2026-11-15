> **Not a source of truth.** These are opinions. They may be wrong. [Disclaimer](DISCLAIMER.md) · [FINDINGS.md](FINDINGS.md)

# Recommendations

Nothing below is a request to the Kaspa core developers, and nothing was posted on an upstream repository. These are items that, from this reading, might be worth a look, plus five Testnet-10 (TN10) test ideas that have not been run.

## Five items that might be worth a look

1. **R0 settlement capacity looks like one proof per block, not two (O9, with O2).** A public TN10 settlement transaction reads mass 476,260 of a 500,000 compute limit, and the developers' own benchmark reports 473,148. Network-wide that would be about 10 RISC Zero succinct settlements a second at 10 blocks per second, each filling about 95 percent of a block's compute. The same facts withdraw the earlier "under-priced" reading in O2. Evidence is in O9 in [FINDINGS.md](FINDINGS.md). A read-only scan (T1, not run) would check whether any TN10 block actually carries two.

2. **Wallets and the SDK appear to ignore UTXO plurality (O29, O17, and O16).** Covenant and token outputs pay four times the storage mass of a plain output, and the client prices them at plurality 1. This was measured on our TN10 runs (tn-master finding 37: about 4× low; finding 40: hops at about a third of the intended rate; covenant contention report: a 0.05 KAS token output came to storage mass 803,963). The earlier claim that a fee could fall below the relay minimum does not hold: that minimum ignores storage mass. What remains is a lower landing feerate, and a client-side error for small covenant outputs. The code already has a TODO in [#1074](https://github.com/kaspanet/rusty-kaspa/pull/1074).

3. **KIP-16 does not describe the RISC Zero rule that TN10 and, by the same code, mainnet enforce (O34, with O2).** Stack layout, Poseidon2-only, claim shape, and the pinned control root live in code and a lockfile. A RISC Zero upgrade that changes that root would in practice be a hard fork that no KIP currently describes. This is a specification gap, as we read it.

4. **A failed vProgs re-root may park a fold until restart (O20).** The release-candidate code says so in two arms. An RPC blip at the wrong moment may be enough. This is operator liveness, on unmerged prototype code, and we have not reproduced it. T3 (not run) would try to.

5. **Some live consensus rules have unmerged or stale specifications (O1, with O6, O8, O16).** Transaction v1 identifiers and compute budgets are live while KIP-24 and KIP-25 are still open pull requests. KIP-17 still names a deleted parameter. KIP-9 still says 100,000 and "TN11 only". Alternative implementations can only copy rusty-kaspa for those rules today.

Runners-up, if someone is already in those files: O4 and O5 (SilverScript can fail open, by its own documentation), and O7 (covenant-id keying; [kips#49](https://github.com/kaspanet/kips/pull/49) is already open).

## 15 Nov 2026

T1 through T5 are still not run. Pre-runs 31 through 46 do not run them. Pre-run 47 was still open while this note was written, and its probe is the record of that window, so we did not spend tKAS on T2, T3 or T4 beside it.

The list under "Lines that might later belong in the sourced facts file" was the 14 Nov list. On 15 Nov, [kaspa-master-file](https://github.com/STP-KAS/kaspa-master-file) main `c22dd36` (sweep `caa2ece`) already carries, in the README "Code facts" row, the relay-fee exclusion of storage mass, the mainnet override refusal, the v1 txid preimage, the three mass limits, the ZK precompile costs and the #868 cut, the #971 STARK benchmark, the wallet SDK plurality of 1, the v2.1.0 versus master standard-mass constant, and the vprogs Groth16 settlement commit `1bdd6124`. We did not add those lines. What that row still does not carry is the public TN10 mass of transaction `58a9dabac2e18aba49d8194d8b4bc5e8565af2dc9399c10409a3547102238793` (476,260). kaspaexplained.com/status was not fetched again on 15 Nov, so O13 still rests on the 14 Nov read.

## TN10 test ideas (described only; nothing run)

These are the smallest tests that would settle a remaining question. T1 and T5 only read existing data and spend nothing. T2, T3 and T4 would spend tKAS on TN10 only, and only if someone later decides to run them. Never mainnet. T3 may need a build of the vProgs runner; that would be a separate decision. tKAS has no value.

| # | For | What | Spend | What it would settle |
| --- | --- | --- | --- | --- |
| T1 | O9 | A read-only scan of TN10 blocks for spends of RISC Zero covenants (start with the hosted settlement covenant `a61d55c1…29d7`): the mass of each, and whether any block carries two. The same for any Groth16 settlement found. | 0 | One versus two RISC Zero proofs per block; Groth16 mass |
| T2 | O29, O17 | With the released v2.1.0 SDK and `feeRate` set, build sends with one covenant-bound output at 0.06, 0.1 and 0.2 tKAS; submit only the 0.2 one; read the node's storage mass and feerate back. | under 1 tKAS | Client error threshold; feerate gap |
| T3 | O20 | Run the vProgs release-candidate runner against our own TN10 node; drop that node's wRPC for about 5 seconds while a re-root is pending; see whether settlement resumes without a runner restart. No outside node would be touched. | about 0 | Whether the park is real in practice |
| T4 | O4 | Compile SilverScript's own documented example `int unused = 1 / 0;` with silverc v1.0.0; lock 0.2 tKAS under it on TN10; spend it once. | under 0.5 tKAS | Whether the shipped compiler removes the failing operation |
| T5 | O7 | Off-chain, recompute a TN10 covenant id with keyed BLAKE2b and with personalised BLAKE2b; compare both with the node's `covenant_id`. | 0 | KIP-20 keying, with a test vector |

## Lines that might later belong in the sourced facts file

These are not recommendations to change consensus. They are candidate facts for the public [STP-KAS/kaspa-master-file](https://github.com/STP-KAS/kaspa-master-file), and only if a fresh primary-source read still supports them. They have not been added.

- **RISC Zero settlement mass on TN10.** Transaction `58a9dabac2e18aba49d8194d8b4bc5e8565af2dc9399c10409a3547102238793` (version 1, accepted 10 Nov 2026 18:08:57 CET) reads mass 476,260, a 223,666-byte signature script, and compute budget 2,500 ([api-tn10.kaspa.org](https://api-tn10.kaspa.org)). Together with rusty-kaspa commit [`f1370755`](https://github.com/kaspanet/rusty-kaspa/commit/f1370755) ("single_stark: compute mass 473148"), this could source "one RISC Zero succinct verify per block". It is a third-party transaction and would need a fresh read.
- **The relay minimum fee excludes storage mass**, at rusty-kaspa `5417ed03`, `mining/src/mempool/check_transaction_standard.rs` lines 67–75 (quoted in O29). Check first whether the master file already carries this.
- **vProgs has a Groth16 settlement variant** since commit `1bdd612` ([vprogs#52](https://github.com/kaspanet/vprogs/pull/52), 18 Jun 2026), release-candidate `34f9e05e`, `settlement.rs` lines 95–97.
- **kaspad refuses override parameters on mainnet**, `kaspad/src/daemon.rs` lines 318–321.
- **The wasm `calculateStorageMass` helper counts plurality 1** at master `5417ed03` (`wallet/core/src/wasm/tx/mass.rs` lines 120–122), and the v2.1.0 wallet guard is still 100,000.
- **Version-1 transaction identifiers exclude signature scripts**, `consensus/core/src/hashing/tx.rs` lines 176–177.
- **kaspaexplained.com/status**, "Last checked Nov 11, 2026" when read on 14 Nov 2026, still shows a single 500,000 mass limit and one "KIP-22".
- **RISC Zero price history:** [#775](https://github.com/kaspanet/rusty-kaspa/pull/775) had 740 sigop units = 740,000 grams, above the 500,000 compute limit that [#868](https://github.com/kaspanet/rusty-kaspa/pull/868) introduced together with the cut to 250.
