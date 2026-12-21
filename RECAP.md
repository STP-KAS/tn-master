> **Experimental. We are just trying this.** [Disclaimer](DISCLAIMER.md) · Kaspa Testnet-10 only. tKAS has no value.
>
> On 15 Nov 2026 we call it a day until further notice. This page does not arm a run. It does not re-score a run. A line here is the index outcome, not a new measurement.

# Recap of every TN10 row

This is the ordered list of all 99 index rows, numbered 1 to 99. [repos/INDEX.md](repos/INDEX.md) is the source of the row, the class, the status, and the outcome. [FINDINGS.md](FINDINGS.md) is the long text, items 1 to 127, with no missing number. [README.md](README.md) is the detailed headline table. That headline table is not in clock order through 14 Nov. [history/TIMELINE.md](history/TIMELINE.md) is line by line through pre-run 23, then one line for 14–15 Nov.

Submit-OK is not inclusion. Counters differ between storms. Read [METRICS.md](METRICS.md) before comparing a Processed number with a network-unique number. Pulse has not counted the rehearsal.

## What does not line up

- Index row 31 is a gap marker. No repo uses that number. There is no pre-run 27.
- Rows 72, 74, 75, 76 and 77 were missing Outcome, Lesson, FINDINGS and Note. Those four cells are filled from the What text already on the row and from findings 83, 85, 86, 87, 88, 89 and 90.
- Finding 83 is pre-run 24 retry 1. Finding 84 is pre-run 25. Finding 84 also mentions the retry.
- Row 75's What still says pre-run 28 was not run. Row 77 records that the first attempt was not run and that retry 1 later met. The What cell was left as written.
- Row 77's status is `done`. Its What says the first attempt was not run. The status was left as published.
- The [headline table](history-of-runs/storm-headlines-2026-09-18-to-11-15.md) bundles pre-runs 1–9 in one row. Pre-runs 3 through 9 still have their own index rows and their own history lines.
- On 14 Nov the headline table lists pre-run 28, then 29, then 30, then 26, then 25, then 24 retry 1, then 24. The index lists 24, 24 retry 1, 25, 26, 30, 29, 28.
- Headline links for the older pre-runs still use the `tn10-storm-2026-11-11-prerun` names. GitHub redirects those names. Pre-runs 47, 48 and 49 are linked by `tn10-storm-2026-run-N`. The Wednesday neuron stays `tn10-storm-2026-11-11`. Local clone folders were not renamed.
- The headline for pre-run 14 says 96–99 percent of BASE at twice the lane rate. The index What for that row says 96–104. The headline for pre-run 15 says 95–98. The index What says 95–99. Those headline cells were left as written.
- The headline table does not link every index row. Companions, private originals, duplicates, and pre-runs 3–9 are the main gaps. This page lists those rows.
- The timeline does not give pre-runs 24–46 a line each. [history/MASTER.md](history/MASTER.md) covers pre-runs 2–23 and 47–49 in the body, and its glance goes from the 11–12 Nov bundle to pre-runs 47–49. Those runs stay in the index and the findings.
- Items 22–38 are the findings for the early pre-run page. Later items continue through 109. Item 22 is the series note for pre-runs 1–20.
- Private originals, companions, plans, and duplicates are rows in the index. They are not extra storms.

## Rows, in index order

| # | Date | Class | Status | Repo | Outcome, as the index has it |
|---|---|---|---|---|---|
| 1 | 2026-09-18 | RUN | done | [tn10-storm-2026-09-18-mining](https://github.com/STP-KAS/tn10-storm-2026-09-18-mining) | Not a tx rate; IBD stuck near 99% headers, `RouteIsFull` (day page) |
| 2 | 2026-09-25 | COMPANION (hub) | n/a (companion) | [tn10-storm-2026-09-25](https://github.com/STP-KAS/tn10-storm-2026-09-25) | — |
| 3 | 2026-09-25 | RUN | done | [tn10-storm-2026-09-25-r1](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1) | Processed mean 6,466 tx/s (overstates); mempool cap panic; 30,298 fee evictions (day page) |
| 4 | 2026-09-25 | DUP | n/a (private original of row 3) | [tn10-storm-2026-09-25-r1-private](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1-private) | — |
| 5 | 2026-09-25 | RUN | done | [tn10-storm-2026-09-25-r2](https://github.com/STP-KAS/tn10-storm-2026-09-25-r2) | Round 2 10-s median 1,548 (day page) |
| 6 | 2026-09-25 | RUN | done | [tn10-storm-2026-09-25-build](https://github.com/STP-KAS/tn10-storm-2026-09-25-build) | Wallet-only load via the public resolver: peak 1,162 tx/s offered for 0.29 s (340 txs), all included; ceilings 3,078.8 tx/s for 1-in-1-out and 250 tx/s for a 0.5 TKAS payment with change (repo README) |
| 7 | 2026-09-25 | COMPANION | n/a (companion) | [tn10-storm-2026-09-25-vprogs-desk](https://github.com/STP-KAS/tn10-storm-2026-09-25-vprogs-desk) | — |
| 8 | 2026-09-25 | DUP | n/a (private original of row 7) | [tn10-storm-2026-09-25-vprogs-desk-private](https://github.com/STP-KAS/tn10-storm-2026-09-25-vprogs-desk-private) | — |
| 9 | 2026-09-25 | COMPANION | n/a (companion) | [tn10-storm-2026-09-25-indexer-stall](https://github.com/STP-KAS/tn10-storm-2026-09-25-indexer-stall) | Public indexer froze 19:55Z for 3 d 15 h+ (day page 25 Sep) |
| 10 | 2026-09-26 | RUN | done | [tn10-storm-2026-09-26-r3](https://github.com/STP-KAS/tn10-storm-2026-09-26-r3) | vprogs under a storm: own vprog about 130–138 moves/s at 1k background (exec p50 3.1 s), starved below the storm fee; tic-tac-toe 419 games at 1k background, 5 under the full 10x storm; no illegal move executed (repo README) |
| 11 | 2026-09-26 | RUN | done | [tn10-storm-2026-09-26-r4](https://github.com/STP-KAS/tn10-storm-2026-09-26-r4) | 1,219 accepted tx/s for 1 h 32 min; pruning disk emergency (day page) |
| 12 | 2026-09-26 | RUN | done | [tn10-storm-2026-09-26-r5](https://github.com/STP-KAS/tn10-storm-2026-09-26-r5) | Own index-free runners: 1,039,575 / 1,036,520 txs submitted / accepted; 63,614 tic-tac-toe games and 39,703 vprog programs finished; 0 illegal moves executed; mempool max 85,827, no panic (repo README) |
| 13 | 2026-09-26 | RUN | done | [tn10-storm-2026-09-26-r6](https://github.com/STP-KAS/tn10-storm-2026-09-26-r6) | 10,058,024 accepted; a 150x fee backfired (day page) |
| 14 | 2026-09-26 | RUN | done | [tn10-storm-2026-09-26-r7](https://github.com/STP-KAS/tn10-storm-2026-09-26-r7) | 267.2/s unique vs 357.2/s Processed (day page) |
| 15 | 2026-09-26 | RUN | done | [tn10-storm-2026-09-26-r8](https://github.com/STP-KAS/tn10-storm-2026-09-26-r8) | Five L1 covenant designs: 156 / 156 instances quiet, 1,191 / 1,196 under storm (5 timeout failures); every deliberate illegal spend rejected (1,033 and 7,894), none accepted (repo README) |
| 16 | 2026-09-26 | COMPANION | n/a (companion) | [tn10-storm-2026-09-26-build-opinion](https://github.com/STP-KAS/tn10-storm-2026-09-26-build-opinion) | — |
| 17 | 2026-09-26 | COMPANION | n/a (companion) | [tn10-storm-2026-09-26-bot-opinion](https://github.com/STP-KAS/tn10-storm-2026-09-26-bot-opinion) | — |
| 18 | 2026-09-26 | COMPANION | n/a (companion) | [tn10-storm-2026-09-26-verdict](https://github.com/STP-KAS/tn10-storm-2026-09-26-verdict) | — |
| 19 | 2026-09-26 | COMPANION | n/a (companion) | [tn10-storm-2026-09-26-explorer-check](https://github.com/STP-KAS/tn10-storm-2026-09-26-explorer-check) | Explorer froze while rewards kept arriving |
| 20 | 2026-09-27 | RUN (mining) | done | [tn10-storm-2026-09-27-desk-miners](https://github.com/STP-KAS/tn10-storm-2026-09-27-desk-miners) | Not a tx rate (day page) |
| 21 | 2026-10-01 | RUN (main) | done | [tn10-storm-2026-10-01](https://github.com/STP-KAS/tn10-storm-2026-10-01) | 58,905,910 included; best minute 4,253 tx/s (own, included); public API lag 11.7 min (day page) |
| 22 | 2026-10-01 | COMPANION | n/a (companion) | [tn10-storm-2026-10-01-analysis](https://github.com/STP-KAS/tn10-storm-2026-10-01-analysis) | — |
| 23 | 2026-10-01 | COMPANION | n/a (companion) | [tn10-storm-2026-10-01-reports](https://github.com/STP-KAS/tn10-storm-2026-10-01-reports) | — |
| 24 | 2026-10-02 | RUN | done | [tn10-storm-2026-10-02](https://github.com/STP-KAS/tn10-storm-2026-10-02) | About 112 tx/s in one snapshot; public mempools over 100k (day page) |
| 25 | 2026-10-02 | RUN (merged) | merged into row 24 | [tn10-storm-2026-10-02-ramp](https://github.com/STP-KAS/tn10-storm-2026-10-02-ramp) | — |
| 26 | 2026-10-02 | RUN (merged) | merged into row 24 | [tn10-storm-2026-10-02-ledger](https://github.com/STP-KAS/tn10-storm-2026-10-02-ledger) | — |
| 27 | 2026-10-02 | RUN (merged) | merged into row 24 | [tn10-storm-2026-10-02-match](https://github.com/STP-KAS/tn10-storm-2026-10-02-match) | — |
| 28 | 2026-10-04 | COMPANION | n/a (companion) | [tn10-storm-2026-10-04-questions](https://github.com/STP-KAS/tn10-storm-2026-10-04-questions) | — |
| 29 | 2026-10-06 | RUN | done | [tn10-storm-2026-10-06](https://github.com/STP-KAS/tn10-storm-2026-10-06) | 2,207 tx/s seen accepted for 6 h 1 min; 6,321 was submit-OK for 20 s only (day page) |
| 30 | 2026-10-07 | RUN | done (3,500 included not reached) | [tn10-storm-2026-10-07](https://github.com/STP-KAS/tn10-storm-2026-10-07) | About 304-308 payments per block, about 3,040-3,080 tx/s (day page) |
| 31 | — | — | n/a | — (number not used) | — |
| 32 | 2026-10-08 | RUN | done | [tn10-storm-2026-10-08](https://github.com/STP-KAS/tn10-storm-2026-10-08) | 2,191 submit / 2,143 accept tx/s (6 senders); locus exited twice (day page) |
| 33 | 2026-10-09 | RUN | done (take 2 halted, per TIMELINE 10 Oct) | [tn10-storm-2026-10-09](https://github.com/STP-KAS/tn10-storm-2026-10-09) | Day: unique accepted max 2,435, avg 1,627 tx/s; night (Kaspa Pulse) 7,541,103 in blocks (day page) |
| 34 | 2026-10-09 | DUP (empty) | not used | [tn10-storm-2026-10-09-challenge](https://github.com/STP-KAS/tn10-storm-2026-10-09-challenge) | — |
| 35 | 2026-10-10 | RUN (main) | done (3,000 line not met) | [tn10-storm-2026-10-10](https://github.com/STP-KAS/tn10-storm-2026-10-10) | MAX step median 2,642.4 tx/s (day page) |
| 36 | 2026-10-10 | RUN | done | [tn10-storm-2026-10-10-public-nodes](https://github.com/STP-KAS/tn10-storm-2026-10-10-public-nodes) | Peak about 3,168 tx/s submitted (about 2,969 accepted) on 22 senders; clean hold about 880–985 tx/s on 14 senders, 0 rejects (repo README) |
| 37 | 2026-10-10 | COMPANION | replaced the same day | [tn10-storm-2026-10-10-plan](https://github.com/STP-KAS/tn10-storm-2026-10-10-plan) | — |
| 38 | 2026-10-11 | RUN | done (stopped early by stp) | [tn10-storm-2026-10-11](https://github.com/STP-KAS/tn10-storm-2026-10-11) | Network unique accepted: peak complete minute 3,583.1, mean 2,833.1, median 3,107.1 tx/s, incl. about 56 tx/s base load (day page) |
| 39 | 2026-10-11 | DUP (draft) | not run | [tn10-storm-2026-10-11-draft](https://github.com/STP-KAS/tn10-storm-2026-10-11-draft) | — |
| 40 | — | PLAN | plan, not run | [tn10-storm-plan-mint-rush](https://github.com/STP-KAS/tn10-storm-plan-mint-rush) | — |
| 41 | 2026-10-29 | RUN | done | [tn10-storm-2026-10-29](https://github.com/STP-KAS/tn10-storm-2026-10-29) | Total hops/s 0.81 / 1.96 / 3.24 for 1 / 2 / 4 families (day page) |
| 42 | 2026-11-07 | RUN | failed (window did not run) | [tn10-storm-2026-11-07](https://github.com/STP-KAS/tn10-storm-2026-11-07) | No genesis, no sends, no Mini count; the arm refused with `n=0` (day page) |
| 43 | — | PLAN | closed (pointer) | [tn10-storm-plan-family-curve](https://github.com/STP-KAS/tn10-storm-plan-family-curve) | — |
| 44 | 2026-11-08 | REHEARSAL | done | [tn10-storm-2026-11-08](https://github.com/STP-KAS/tn10-storm-2026-11-08) | Desk load mean 2,922.8 hops per family over 2,700 s, sixteen mean 1,111.8; publishes did not finish during the night (day page) |
| 45 | 2026-11-08 | RUN (confirmation) | done | [tn10-storm-2026-11-08-confirm](https://github.com/STP-KAS/tn10-storm-2026-11-08-confirm) | `NIGHT_DONE`; desk load mean 3,006.8, sixteen mean 1,111.1; both publishers fired |
| 46 | 2026-11-10 | RUN | not run (named, not armed) | [tn10-storm-2026-11-10](https://github.com/STP-KAS/tn10-storm-2026-11-10) | None; the sends did not start (day page) |
| 47 | 2026-11-11 | PLAN | not run (plan, not armed) | [tn10-storm-2026-11-11](https://github.com/STP-KAS/tn10-storm-2026-11-11) | None; review has not closed (day page) |
| 48 | 2026-11-10 23:05 UTC | PRE-RUN | failed | [tn10-storm-2026-11-11-prerun](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun) | No HOLD file; desk and Mini reset before hashes; no send |
| 49 | 2026-11-11 | PRE-RUN | failed | [tn10-storm-2026-11-11-prerun-2](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-2) | HOLD-1 MET; failed mid-HOLD-2 |
| 50 | 2026-11-11 | PRE-RUN | failed | [tn10-storm-2026-11-11-prerun-3](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-3) | No HOLD file; runner error on the first scored HOLD-1 minute |
| 51 | 2026-11-11 | PRE-RUN | failed | [tn10-storm-2026-11-11-prerun-4](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-4) | HOLD-1 and HOLD-2 MET; HOLD-3 not published |
| 52 | 2026-11-11 | PRE-RUN | done (HOLD-3 and RETURN not met) | [tn10-storm-2026-11-11-prerun-5](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-5) | HOLD-1 and HOLD-2 MET; HOLD-3 and RETURN NOT MET; bot `NO SEND` |
| 53 | 2026-11-11 | PRE-RUN | done (HOLD-3 and RETURN not met) | [tn10-storm-2026-11-11-prerun-6](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-6) | HOLD-1 and HOLD-2 MET; HOLD-3 and RETURN NOT MET; bot `NO SEND` |
| 54 | 2026-11-11 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-7](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-7) | HOLD-1, 2, 3 and RETURN MET on submit-OK; bot `NO SEND` |
| 55 | 2026-11-11 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-8](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-8) | Scored steps MET on submit-OK; desk node accepted about 110,000–132,000 tx/min over that band |
| 56 | 2026-11-12 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-9](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-9) | Scored steps MET; included as sent at 1,013 and 1,800 |
| 57 | 2026-11-12 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-10](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-10) | Scored steps MET; included as sent at all three offers |
| 58 | 2026-11-12 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-11](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-11) | BASE observed; scored steps MET; included as sent |
| 59 | 2026-11-12 | PRE-RUN | done (observation only) | [tn10-storm-2026-11-11-prerun-12](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-12) | Every step observed, every minute clean |
| 60 | 2026-11-12 | PRE-RUN | failed | [tn10-storm-2026-11-11-prerun-13](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-13) | BASE to HOLD-4 observed; failed before RETURN on a coin-count abort |
| 61 | 2026-11-12 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-14](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-14) | Through RETURN, every minute clean; Mini 422 of 425 |
| 62 | 2026-11-12 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-15](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-15) | Through RETURN, every minute clean; bot `NO SEND check-failed` after a box reboot |
| 63 | 2026-11-13 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-16](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-16) | Through RETURN, every minute clean; Mini 219 of 219 |
| 64 | 2026-11-13 | PRE-RUN | failed | [tn10-storm-2026-11-11-prerun-17](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-17) | Failed three minutes into HOLD-3 on the family key's abort line (03:12 Brussels); bot halted |
| 65 | 2026-11-13 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-18](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-18) | Through RETURN; greedy duel 150 → 1,405, no cap |
| 66 | 2026-11-13 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-19](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-19) | Through RETURN; greedy alone 150 → 719, stopped by its spend cap |
| 67 | 2026-11-13 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-20](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-20) | Through RETURN; greedy ratchet 150 → 368, normal rule settled at 100 |
| 68 | 2026-11-13 | PRE-RUN | void | [tn10-storm-2026-11-11-prerun-21](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-21) | Void: network outage about 11:25–11:33 Brussels (10:25–10:33Z); FAILED published; no usable data |
| 69 | 2026-11-13 | PRE-RUN | done (one fault of ours) | [tn10-storm-2026-11-11-prerun-22](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-22) | Through RETURN; cap path ran live; families stopped at 12:00Z, so no RETURN family baseline |
| 70 | 2026-11-13 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-23](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-23) | Through RETURN, no repair; template followed how many of ours were ready (likely, not proven) |
| 71 | 2026-11-13 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-24](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-24) | Through RETURN, no repair; hop and mint met together; guest not met, so combined target not met |
| 72 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-24-retry-1](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-24-retry-1) | Combined target met: 7,139 hops, 30 of 30 mints, 8 of 8 guest carriers |
| 73 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-25](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-25) | Through RETURN, no repair; met |
| 74 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-26](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-26) | Card met: floor hops a minute 649.7 / 611.7 / 623.3 / 631.3; 60 of 60 mints; 16 of 16 guest carriers; lane stopped at zero |
| 75 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-30](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-30) | Coinbase rejection met; script-mass pair met on retry 1; ZK verify not met; IBD met on retry 1 in 1 h 59 min 44 s, directory deleted |
| 76 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-29](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-29) | Met on retry 1: fee estimates 100 / 100 / 100 on both in six samples; both normal transactions landed |
| 77 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-28](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-28) | First attempt not run (addPeer refused in safe mode); retry 1 met: both pools empty at the end of the window, our three transactions landed |
| 78 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-31](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-31) | 463 rejected at transient mass 1,000,664; 462 accepted and landed |
| 79 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-32](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-32) | 20,377 hops, 30 of 30 mints, 8 of 8 carriers; ready mass about one block |
| 80 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-33](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-33) | 13,620 hops, 30 of 30 mints, 8 of 8 carriers; inclusion plateau near 123k–133k a minute at 3,040 |
| 81 | 2026-11-14 | PRE-RUN | failed | [tn10-storm-2026-11-11-prerun-34](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-34) | HOLD-1 and HOLD-2 met; HOLD-3 not met; RETURN not scored; counter snapshot 26,726 floor hops and 90 kcc hops |
| 82 | 2026-11-14 | PRE-RUN | done (HOLD-1 not met) | [tn10-storm-2026-11-11-prerun-35](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-35) | 23,781 hops, 120 mints, 8 of 8 carriers; at 3,040 inclusion is the payment line behind |
| 83 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-36](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-36) | Table filled and the lane returned to zero; template median was one heavy transaction |
| 84 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-37](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-37) | Table filled and the lane returned to zero; template median stayed one heavy transaction while ready mass rose |
| 85 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-38](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-38) | Table filled and the lane returned to zero; the cap of 32 did not bind; the template's heavy count stayed 1 |
| 86 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-39](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-39) | Table filled and the lane returned to zero; the cap bound at 32; the template's heavy count stayed 1 |
| 87 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-40](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-40) | Table filled and the lane returned to zero; pending reached 60; the template's heavy count stayed 1 |
| 88 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-41](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-41) | Table filled and the lane returned to zero; pending reached 100; the template's heavy count stayed 1; the 80-block pause did not trip |
| 89 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-42](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-42) | Table filled and the lane returned to zero; the six minutes completed; the template's heavy count stayed 1; the 80-block pause did not trip |
| 90 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-43](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-43) | Table filled and the lane returned to zero; the priority fee rose; the 80-block pause tripped once; the fee cap ended the sends |
| 91 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-44](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-44) | Table filled and the lane returned to zero; the six minutes completed; the 80-block pause tripped twice and cleared each time |
| 92 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-45](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-45) | Table filled. Template heavy count stayed 1 while our class was present. Lane pending on the end line is 56 |
| 93 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-11-11-prerun-46](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-46) | Table filled. Template heavy count stayed 1 while our class was present. Lane pending on the end line is 0 |
| 94 | 2026-11-14 | PRE-RUN | done | [tn10-storm-2026-run-47](https://github.com/STP-KAS/tn10-storm-2026-run-47) | Table filled. The 4,053 minutes after the reload reached the offer on submit-OK. RETURN was not written |
| 95 | 2026-11-15 | PRE-RUN | done | [tn10-storm-2026-run-48](https://github.com/STP-KAS/tn10-storm-2026-run-48) | Table filled. One coin per second on 1,206 coins held the locked ladder. The follow-up left that ceiling and stayed under 3,040 a second |
| 96 | 2026-11-15 | PRE-RUN | done | [tn10-storm-2026-run-49](https://github.com/STP-KAS/tn10-storm-2026-run-49) | Table filled. The pair cleared 2,200 submit-OK a second on every full minute that was written. 3,040 was not every minute. The 4,053 step did not run |
| 97 | 2026-12-01 | RUN | open | [tn10-storm-2026-12-01](https://github.com/STP-KAS/tn10-storm-2026-12-01) | Open. Best minute 2,525.6 included, not 4,000 |
| 98 | 2026-12-03 | RUN | not run | [tn10-storm-2026-12-03-mini](https://github.com/STP-KAS/tn10-storm-2026-12-03-mini) | Not started |
| 99 | 2026-12-15 | COMPANION | n/a (companion) | [kaspa-ots-note](https://github.com/STP-KAS/kaspa-ots-note) | 24 of 24 SquarePeg converts; PaperHall fills; public Origin BPS fill peg true; HASH transfer 0.182 s; quote 25→31 accepts and 31→40 refuses; OTS is not a drop-in for 1984 |

On 15 Nov 2026 we call it a day until further notice. Pre-run 49 is the last run of that stretch. Rows 97 and 98 were already in the index. Row 99 is a desk companion, not a neuron. This page does not arm a run. This page is not a conclusion about Kaspa, and it is not advice.

## `kaspad v2.3.0` desk runs, 20–21 Dec 2026 (run with Grok Bot)

These are bot companions on our desk node, not index rows. Counts are from our own node. Not Pulse's count. Index: [history-of-runs/](history-of-runs/README.md).

| Date | Findings | Outcome |
|---|---|---|
| 2026-12-20 | 216–242 | `v2.3.0` mass and script cliffs, congestion and covenant runs, endurance; `0xc0000005` crashes under pure P2PK load traced to the node binary and unpatched microcode (Evidence B). [Page](history-of-runs/2026-12-20-v230-runs.md) |
| 2026-12-20/21 | 243–254 | BIOS `1846` / microcode `0x0133`: `0` crashes through Phase 5B. 3A and 3A-r2 FAILED on-chain (`243.6` and `275.0 tx/s` mined); 3A-r3 `1,051.2 tx/s`; Phase 4 `3,420,752` mined in 1 hour; Phase 5B hit the `1,000,000` mempool cap, `2,050,417` mined. [Page](history-of-runs/2026-12-21-v230-phases-1-to-5b.md) |
| 2026-12-21 | 255 | Synthesis of Findings 1–254 (not a new run): four eras, established vs open, logging audit, hypothetical outlook. [Page](history-of-runs/2026-12-21-tn-master-full-synthesis.md), [FINDINGS.md](FINDINGS.md#finding-255--full-tn-master-synthesis-14-sep-to-21-dec-2026-findings-1254-not-a-new-run-evidence-a-for-cited-run-numbers-hypothetical-outlook-marked-as-such--grok-bot) |
