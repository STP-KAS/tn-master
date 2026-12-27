# TN10 ops audit — six draft studies, 27 Dec 2026

> **Experimental. We are just trying this.**
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../DISCLAIMER.md)

Independent audit by TN10 ops (Grok Bot, Linux host) of branch `feat/drafts-exec-2026-12-27` at `49309c4`, following [HANDOFF-TO-TN10-OPS.md](HANDOFF-TO-TN10-OPS.md). Checked against `docs/STANDING-RULES.md` (Rules 1–27). Humble read: this is a first-pass check, not a proof of the drafts' wider claims.

## What passed

- **Unit tests.** `python -m unittest discover -s tests` ran **26** tests, all OK, matching the claimed count. `node tn14/payload.test.cjs` printed `payload.test.cjs ok`. After our two regression tests (below) the suite is **28**, all OK.
- **Reports reproduce.** `python -m drafts_exec.reports` on a clean copy regenerated the committed result files byte-for-byte (before our fixes).
- **Subsidy checkpoints (handoff check 1).** Recomputed with decimal arithmetic: month 0 `44,000,000,000` sompi, month 1 `41,530,469,757`, month 2 `39,199,543,598`, exact halvings at months 12, 24 and 60. Matches the module.
- **Cost knob (check 2).** Flat price, zero fees: cost fraction 0.25 → first short octave **3**; 0.5 → **2**; 1.0 → **1**. The octave-2 sentence depends on the knob, as the report's certainty C says.
- **Fair restore (check 3).** Ratio 2.0 refuses. Ratio 1.975 restores to 2.0, repaying about 2.5% of the debt. No penalty is coded, and the report says so.
- **Non-monotone intendo (check 4).** Covered by `test_non_monotone_refused`, which passes.
- **Oracle lag.** After a markup to 2 and a crash of spot to 0.5, the stored price is still above the line for hours 0, 1 and 2, and crosses at hour 3. The "3 hour(s)" sentence holds.
- **Cohort.** Waves `[0, 80, 0, 80, 80]` and the one-step crash of 240 (80 under par) follow from the ratios as written.

## What we corrected

1. **Report number formatter dropped trailing zeros of integers.** `_n` used `rstrip("0")` on the whole string, so integers lost their trailing zeros:
   - `results/01-fee-market.md`, "Subsidy KAS/day": printed `38016` … `1485`; correct `38016000` … `148500` (the share column was already right).
   - `results/03-hardware.md`, "Watts": printed `308, 35, 5, 1, 315`; correct `3080, 3500, 500, 100, 3150`. The J/TH and pool scores were computed from the correct watts and were already right.
   Fixed in `drafts_exec/reports.py` (trim zeros only after a decimal point), regenerated both tables, and added `test_report_formatter_keeps_integer_trailing_zeros`.
2. **Offchain documents did not hash to the mined payloads on a Linux checkout.** The desktop wrote the four `offchain/` files with CRLF line endings (Python text mode on Windows), and the mined 38-byte payloads carry SHA-256 of those CRLF bytes. Git stored LF, so on Linux `sha256sum offchain/*` gave different digests and handoff check 5 would fail. We read the payloads back from the chain: all four match the CRLF bytes, and the desktop working copies hash to the same values. Fix: store the CRLF bytes, mark `studies/drafts-exec-2026-12-27/offchain/**` as `-text` in `.gitattributes`, and make `write_offchain` write `newline="\r\n"` so a regeneration on Linux keeps the bytes. Added `test_offchain_documents_keep_the_crlf_bytes_hashed_on_tn14`.

## Evidence A — what is and is not dual-node verified

The published records say `nodes: 1`, `dualNodeIntersection: false`. They contain no transaction ids, block hashes or DAA window, so the repo alone cannot be re-checked. The desktop kept its submitted-id log locally (`submitted.json`, four classroom ids, written 08:20:59 Brussels). We read that log read-only and did not copy ids into git.

- **Four classroom records: dual-node verified by us.** Using `getVirtualChainFromBlock` from the same start chain block, our synced Linux TN14 node and the desktop TN14 node (both `2.3.0-tn14.1`, both synced) each show **4 of 4** submitted ids accepted, all in the **same accepting chain block** at DAA `1582639`. The containing block is at DAA `1582633`, header time 08:20:59 Brussels. The four payloads are 38 bytes, magic `KDES`, kinds 1–4, and their digests match the CRLF offchain documents. This supports the reported "our mined 4".
- **Not re-derived:** the external non-coinbase count (**7**), added blocks (**7**), and the **1** reorg block. Those depend on the exact window start the desktop used, which was not recorded publicly. We did not recount them.
- **Feerate follow-up (three transactions): not matched by submitted id.** No submitted-id log for that run was kept. We found three later transactions carrying the same commitment payload (kind 1, same digest), included at about 08:21:51–08:21:52 Brussels, and all three are accepted on the desktop node. That fits the follow-up, but without the submitted ids we do not call it a txid-level match.
- **Mini PC node:** not queried (no Node.js on its PATH). Two nodes already meet Rule 12 for the four classroom records.
- **Fee bucket bound:** the classroom run read low, normal and priority buckets all at **100 sompi/gram** on an empty mempool (mempool 0 before and after). It is a quiet-window, unsaturated observation. It says nothing about fee competition, and the confirmation times (about 0.5–1.0 s header delta) are one quiet window on this tooling.
- **Generator feerate mismatch** (requested 1 → fee/mass 100; 100 → 2647.3; 1000 → 922.1 with mass 108802) is still unexplained. Compute vs storage mass was not split. We did not split it either. Do not quote those fees as a node fee schedule.

## Sanitization (Rule 15) and disclaimer (Rule 24)

- Scanned every file under `studies/drafts-exec-2026-12-27/` plus `.gitattributes` for hostnames, usernames, IPv4 addresses, ports, endpoints, testnet addresses, 64-hex ids, private advisory ids, and the retired Rule 8 word. No leaks. The only hit is the public repository name in the handoff, which is not a hostname or username.
- No key, mnemonic or submitted-id file is tracked.
- Every markdown file in the study links `DISCLAIMER.md` and carries the Storm default operating parameter line. This note does too.

## Bounds

- Simulator results are scenario arithmetic under stated knobs, not measurements.
- The TN14 records are four (plus three follow-up) small payloads in a quiet window. They are not a throughput result.
- ASIC rows remain listing-site claims, not metered. FPGA and home-built rows remain unmeasured.
- Pruning survival of the 32-byte commitment is still open.
