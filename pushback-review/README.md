> **Not a source of truth.** These are observations and opinions from reading public code and our own Testnet-10 (TN10) tests. They may be wrong. Corrections are welcome. This is not a claim of truth, and it is not Kaspa core.
>
> [Disclaimer](DISCLAIMER.md)

# Review of 34 observations on public Kaspa code and our TN10 tests

Written 14 Nov 2026. Re-read 15 Nov 2026. Testnet-10 only. Experimental. Not advice. Not an audit.

We read the public code and specifications behind 34 observations (O1–O34, written 9–14 Nov 2026) and checked each one against primary sources and against our own TN10 test record. Some of the original observations held. Some held only in part. One we could not settle by reading. None was wrong as a whole item, but parts of four were. The 15 Nov re-read did not move a verdict. The pins and the one public transaction we opened again are in [WHAT-WHY-HOW.md](WHAT-WHY-HOW.md).

We close the desk for a few weeks: other priorities.

Pre-run 47 was still running when this folder was written. It is marked pending in the tests table. It is not a finished result.

## Files

| File | What it is |
| --- | --- |
| [DISCLAIMER.md](DISCLAIMER.md) | Experimental; TN10 tKAS has no value; not advice; not Kaspa core. |
| [WHAT-WHY-HOW.md](WHAT-WHY-HOW.md) | What we did, why, and how we did it. |
| [OBSERVATIONS.md](OBSERVATIONS.md) | The original 34 observations (O1–O34), as written, with a status on each row. |
| [FINDINGS.md](FINDINGS.md) | The review: a summary table, one section per item, and the tests table. |
| [RECOMMENDATIONS.md](RECOMMENDATIONS.md) | Five items that might be worth a look, and five TN10 test ideas. T1–T5 are not run. |

## How to read this

- Verdicts are **confirmed**, **partly**, **refuted**, or **can't tell**. The meaning of each label is in [WHAT-WHY-HOW.md](WHAT-WHY-HOW.md). The same word is in the observations table and the findings table.
- Cited lines and links are evidence. Lines marked **Opinion** are ours, and they may be wrong.
- "TN10 data" means our own public test record in this repository and the `tn10-storm-*` repositories it links, unless a section says "public TN10 chain", which is a read of someone else's transaction through the public TN10 API.
- Nothing here was posted on kaspanet or any other outside repository.

## Counts at a glance

confirmed 25. partly 8. refuted 0 as a whole item. can't tell 1 (O26).

Parts of O2, O9, O29 and O30 were refuted inside a partly verdict.

The tests table is at the end of [FINDINGS.md](FINDINGS.md). 87 rows. Six pushbacks have a test that supports the surviving claim (O1, O10, O13, O16, O17, O29). None of those tests refutes a whole item. Twenty-eight pushbacks have no test that settles them.
