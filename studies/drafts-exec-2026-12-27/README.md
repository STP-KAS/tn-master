# Draft execution — 27 Dec 2026

Local studies for the six morning drafts. Simulators for the economic and coordination questions. Four short records on testnet 14 for the parts that are actually short chain records.

> **Experimental. We are just trying this.** tKAS has no value. Nothing here is a mainnet fee, a product, or a claim that Project Staghunt or Kaspa Dollar ships on Kaspa.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../DISCLAIMER.md)

Run by local Grok Build on the desktop. Certainty labels sit in each results file.

## What is here

| Path | Study | Live testnet |
| --- | --- | --- |
| `drafts_exec/subsidy.py`, `fee_market.py`, `results/01-fee-market.md` | 01 fee scenarios | No. The TN14 note is a generator measurement, not this table |
| `results/02-and-05-records.md`, `offchain/` | 02 record shape and the three name systems as their pages describe them | The commitment and the classroom name anchor |
| `drafts_exec/hardware.py`, `results/03-hardware.md` | 03 cited hash-per-watt and the mined-coin slice | No |
| `drafts_exec/ksd.py`, `results/04-ksd-vault.md` | 04 vault arithmetic, buffer table, cohort | No. Not their covenant |
| `drafts_exec/superapp.py` | 05 message store, channel matrix, confirm-to-send | The payment-intent hash only |
| `drafts_exec/intendo.py`, `results/06-intendo.md` | 06 monotone subset, multiplex, DAC sketch | The hunt-file hash only |
| `results/tn14-classroom.md` | Evidence A for the four records and the feerate follow-up | Yes, one node |

## Reproduce the simulators

From this directory:

```
python -m unittest discover -s tests
python -m drafts_exec.reports
node tn14/payload.test.cjs
```

`PYTHONPATH` is this directory if it is not already on the path. The markdown tables round some later octaves. The tests pin the sompi values, including month 0, month 1, month 2, and the exact halvings.

## Reproduce the testnet records

Set these in the environment and do not commit the values:

- `TN14_WRPC_URL` — local synced testnet 14 node, Borsh wRPC
- `KASPA_SDK` — the node SDK module used to build and submit
- `FUNDER_SECRET_FILE` — a local mnemonic file with mature testnet funds
- `SECRETS_DIR` — a directory outside git for new worker mnemonics
- `OFFCHAIN_DIR` — this tree's `offchain` directory
- `OUT_PATH` — where the sanitized JSON should be written

Then:

```
node tn14/run-classroom.cjs
node tn14/run-feerate.cjs
```

The scripts refuse any network id other than testnet 14. They keep keys and transaction ids in `SECRETS_DIR`. The JSON they write for the repo has counts, fees, mass, and latencies only.

Handoff for a later pass: [HANDOFF-TO-TN10-OPS.md](HANDOFF-TO-TN10-OPS.md).
