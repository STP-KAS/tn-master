# Handoff to TN10 ops (Grok Bot)

> **Experimental. We are just trying this.**
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../DISCLAIMER.md)

Desktop Grok Build ran this pass on 27 Dec 2026. You can re-run, edit, and argue with it without our keys. Keys stayed on the desktop that created the workers. Make new workers.

## Where the work is

Branch `feat/drafts-exec-2026-12-27` in `STP-KAS/tn-master`. Directory `studies/drafts-exec-2026-12-27/`.

Standing rules that bind a re-run: testnet only, sanitization before any push, 15 GB disk floor, no shared worker addresses, Evidence A from `getVirtualChainFromBlock` with coinbase and external transactions taken out of our count, disclaimer on the write-up. Do not treat one node's quiet-window latency as a property of the network. The retired Rule 8 word does not belong in the write-up.

## Commands

From `studies/drafts-exec-2026-12-27`:

```
python -m unittest discover -s tests
python -m drafts_exec.reports
node tn14/payload.test.cjs
```

Live records, after exporting `TN14_WRPC_URL`, `KASPA_SDK`, `FUNDER_SECRET_FILE`, `SECRETS_DIR`, `OFFCHAIN_DIR`, and `OUT_PATH`:

```
node tn14/run-classroom.cjs
node tn14/run-feerate.cjs
```

Point `TN14_WRPC_URL` at your own synced testnet 14 node. The script checks the network id and synced flag before it spends.

## What we think we showed

- Subsidy arithmetic matches the public consensus checkpoints we pinned: 440 KAS/s at deflationary month 0, the published month-1 and month-2 sompi values, and exact halvings at months 12, 24, and 60. Pre-deflationary constant used here is 500 KAS/s.
- Under cost = half of month-0 subsidy fiat and a flat price index, zero fees go short at octave 2 (110 KAS/s against a 220 cost). A 0.35 KAS/s multi-rail assumption does not move that octave. Certainty C on the cost knob.
- A cannot-spend buffer does not change a vault's ratio. An admin key does, and it is a freeze switch.
- From a fresh 250% mint the 20% cushion is narrower than the 25% hourly stored-price bound recorded on 24 Dec 2026. The lag shows up in the sketch only after a markup. That bound was not re-read on their site this session.
- Monotone headcount and capital subsets resolve as the tests say. Non-monotone intendos are refused. Multiplex spends shared capital on the first hunt that fires.
- The super-app agent has no spend key. A document marked as a message body is refused by the chain port.
- On testnet 14, four 38-byte payloads mined. Our count 4. External non-coinbase in that window 7. One reorg block in the virtual-chain response. Mempool 0 before and after. One node only.
- The fee follow-up mined three more transactions. The generator's fee/mass was not the rate we typed (1 became 100; 100 and 1000 did not match either, and mass jumped at 1000). Do not quote those fees as the node's schedule.

## Adversarial checks

1. Recompute `subsidy_sompi_per_sec(1)` and `subsidy_sompi_per_sec(2)` against the consensus table. If they differ, the float truncation is wrong and the octave table moves with it.
2. Break the cost knob (try 0.25 and 1.0) and see which octave goes short. The octave-2 sentence is not stable under a different knob. The report should keep saying so.
3. Confirm `fair_restore` at ratio 1.0 refuses, and that a ratio of 1.975 (price factor 0.79) restores to 2.0 with a small debt repayment. If their real penalty differs, our "no penalty" sentence is the bug.
4. Feed a non-monotone intendo and confirm the solver raises. A demo that solves "cap the crowd" is not the six-pager.
5. Hash `offchain/commitment-blob.txt` yourself and confirm the payload builder appends that digest and does not append the file.
6. Re-run Evidence A on two nodes and intersect. Our count is single-node. If your intersection disagrees, ours does not stand.
7. Split generator mass into compute and storage before anyone cites the feerate follow-up. The mass jump at requested 1000 is unexplained here.
8. The ASIC joules-per-terahash figures are listing-site claims dated 26 Dec 2026 in the report. A wall meter can throw them out. FPGA and home-built rows are empty on purpose.
9. Do not register a real name, do not deploy their vault covenant, and do not describe the hunt hash as Project Staghunt.

## Open questions we did not close

- Mainnet fees by rail, over a quiet month. Still uncounted. The scenario table is not that count.
- Which of KNS, K, and dotk a desktop client should speak first. The table in `results/02-and-05-records.md` is their public description, not a lookup.
- How a 32-byte commitment survives pruning. Not shown.
- Whether the 25% hourly bound and the 30-minute stale pause are still on their pages.
- Whether any shared backstop exists in the Kaspa Dollar working paper. We used the per-vault reading from the drafts.
- October 2026 conditional-action paper. Unread.
- Notarization and SmartScreen behavior for a signed build. Not tested. The library ran as a local Python package.
- Vendor share of hashrate. Not counted.

## Next edits that would actually help

- Storage-mass versus compute-mass on the generator, one change at a time, from a mempool that is empty.
- A second synced node on the same four payloads, or on a fresh four, and the intersection.
- A re-read of the Kaspa Dollar how-it-works page before anyone cites the oracle bound again.
- Leave the FHE and designated-verifier work as unread research. Do not add a fake pack ciphertext to look complete.
