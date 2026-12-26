> **Experimental. We are just trying this.** [Disclaimer](DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.
>
> **Want the 2-minute summary of what all 255 findings actually showed? Start here:** [history-of-runs/2026-12-21-tn-master-full-synthesis.md](history-of-runs/2026-12-21-tn-master-full-synthesis.md) (synthesis, not a new run). What it means for sequencing on Kaspa, kept narrow: [docs/2026-12-21-kaspa-sequencing-study.md](docs/2026-12-21-kaspa-sequencing-study.md) (study, not a run).
>
> Latest: `kaspad v2.3.0` desk runs on 20–21 Dec 2026, Phases 1 to 5B, through Finding 254 (run with Grok Bot), plus the full synthesis in Finding 255: [history-of-runs/](history-of-runs/README.md). The November run series closed on 15 Nov 2026; testing went on after it. The ordered list of every index row is [RECAP.md](RECAP.md). This page does not arm a run.
>
> **Active (25–26 Dec 2026, Kaspa Testnet-14 / TN14):** our current sequencer-liveness & PQAI burst test program (Fact 1 → Fact 2 → Combined, 3-machine compute, roles, and planned post-Stage-9 developer & core-contributor follow-ups): [docs/2026-12-26-tn14-sequencer-liveness-intent.md](docs/2026-12-26-tn14-sequencer-liveness-intent.md). Latest completed sustained run (75 min, 26 mixed rails + PQ opcodes, `1,424,195` Evidence A mined non-coinbase txs, `0` crashes, `0` reorgs): [history-of-runs/2026-12-26-tn14-track-a-stage8-sustained-75m.md](history-of-runs/2026-12-26-tn14-track-a-stage8-sustained-75m.md).

# tn-master: every TN10 run, one map

TN10 runs (called storms until 3 Dec 2026) are load tests we ran on Kaspa's Testnet-10 from 18 Sep 2026 on: many senders pushing simple transactions at public and private nodes, then covenant families, then counting what the chain actually accepted. This repo holds no raw data. It links into each run repo.

## Read this repo in this order

1. [DISCLAIMER.md](DISCLAIMER.md).
2. [RECAP.md](RECAP.md): every index row, in index order, one outcome line. Not a new measurement.
3. [repos/INDEX.md](repos/INDEX.md): class, status, lesson, and finding numbers.
4. [FINDINGS.md](FINDINGS.md): items 1 to 259, no missing number (255 is a synthesis, not a run).
5. [history-of-runs/README.md](history-of-runs/README.md): every run, newest first, each linked to its analysis. The Key runs table on this page is the short version.
6. [history/TIMELINE.md](history/TIMELINE.md): one line per day, each linked to its analysis.
7. [OBSERVED-FOR-DEVELOPERS.md](OBSERVED-FOR-DEVELOPERS.md): notes from pre-run 9 on. Observations only. Our methods may be wrong.

Review of 34 pushbacks (O1–O34), re-read 15 Nov 2026: [pushback-review/](pushback-review/README.md).

Consolidated `2026-12-20` TN10 `kaspad v2.3.0` Live Field Report (Findings 216–254): [docs/2026-12-20-tn10-v230-field-report.md](docs/2026-12-20-tn10-v230-field-report.md).

**History of runs:** [history-of-runs/](history-of-runs/README.md) is one index of every run we logged, newest first. The older [history/](history/README.md) pages stay where they were.

**20–21 Dec 2026, `kaspad v2.3.0` Phases 1 to 5B (run with Grok Bot):** after a BIOS `1846` / microcode `0x0133` update, our desk node ran crash-free through 30- and 60-minute pure P2PK soaks and then mixed workloads ("rails") with SilverScript covenants. Counted from our own node's mined blocks (`getVirtualChainFromBlock`, not Pulse's count): Phases 3A and 3A-r2 missed 1,000 tx/s on-chain; 3A-r3 held `1,051.2 tx/s`; Phase 4 mined `3,420,752` in one hour; Phase 5B filled the `1,000,000`-tx mempool cap, mined `2,050,417` and showed the cap admits without fee-based eviction. Summary: [history-of-runs/2026-12-21-v230-phases-1-to-5b.md](history-of-runs/2026-12-21-v230-phases-1-to-5b.md); Findings 243–254.

**Every neuron uploads.** A neuron is one run repo, one clock, one question. The day it is created, it gets a row here. The hour the clock closes, the result or the miss is written here. Success and failure both stay. The page is [docs/NEURON.md](docs/NEURON.md). Read it before a test starts.

> ## Thank you, Kaspa Pulse ([@gokugalax](https://x.com/gokugalax), [kaspapulse.com](https://kaspapulse.com))
>
> Since 4 Oct 2026 Kaspa Pulse has counted our runs from the outside, on his own two nodes, and he shaped how we run and count them. These pages rest on his work:
>
> - **The node-dead rule.** A sender stops when its node is dead (RPC failing, not synced, lag over 60 s, or DAA still for 30 s); a failed submit is a reject, never "sent". He spotted our senders firing at a dead node on 9-10 Oct.
> - **The chain count right after END,** on non-archival nodes, before pruning removes the blocks. Every run since 10 Oct has a COUNT step because of him.
> - **The "accepted in blocks" counter:** independent counts by Kaspa Pulse — accepted in block counts on two external nodes, per UTC minute, by block time. It is the cross-check for every headline here ([METRICS.md](METRICS.md)).
> - **The base-load figure:** TN10 carries about **56 tx/s** of base load. Every network count on these pages includes it.
>
> Every input he gave and what we changed: **[credits/KASPA-PULSE.md](credits/KASPA-PULSE.md)**.

## Key runs and milestones

Every run we logged, newest first, each with a link to its analysis: **[history-of-runs/README.md](history-of-runs/README.md)**. The longer per-run headline table for 18 Sep – 15 Nov 2026 moved, unchanged, to [history-of-runs/storm-headlines-2026-09-18-to-11-15.md](history-of-runs/storm-headlines-2026-09-18-to-11-15.md). Counters differ between periods; read [METRICS.md](METRICS.md) before comparing rows. Network counts include TN10 base load of about 56 tx/s (Kaspa Pulse).

| When | What | Number (counter) | Analysis |
|---|---|---|---|
| 18–21 Sep | Farm mining stress, up to 150 CPU miners on one TN10 node | not a tx rate | [storm page](history/storms/2026-09-18.md) |
| 25–26 Sep | Break test, then rounds 2–6 with vprogs | round 4 held 1,219 accepted tx/s for 1 h 32 min | [storm page](history/storms/2026-09-25.md) |
| 1–3 Oct | Box run, legs L1–L4 | 58.9M included, best minute 4,253 tx/s (own, included) | [storm page](history/storms/2026-10-01.md) |
| 6–7 Oct | Build desk | 2,207 tx/s seen accepted for 6 h | [storm page](history/storms/2026-10-06.md) |
| 7 Oct | Mass ceiling | about 3,040 tx/s (block reading, capacity) | [storm page](history/storms/2026-10-07.md) |
| 9–10 Oct | Friday night run | 7,541,103 in blocks (Kaspa Pulse, accepted in blocks) | [storm page](history/storms/2026-10-09.md) |
| 11 Oct | Flat-out run on one clock | peak complete minute 3,583.1, mean 2,833.1 tx/s (network unique) | [storm page](history/storms/2026-10-11.md) |
| 29 Oct | Covenant families in parallel | 0.81 / 1.96 / 3.24 hops/s for 1 / 2 / 4 families | [storm page](history/storms/2026-10-29.md) |
| 7 Nov | Covenant families 1, 2, 4, 8 | failed window, no load | [storm page](history/storms/2026-11-07.md) |
| 8 Nov | Rehearsal and confirmation | confirmation desk load mean 3,006.8 over 2,700 s | [storm page](history/storms/2026-11-08.md) |
| 10 Nov – 15 Nov | Pre-runs 1–49 of the rehearsal | one result per pre-run | [storm page](history/storms/2026-11-11-prerun.md), [headline table](history-of-runs/storm-headlines-2026-09-18-to-11-15.md) |
| 1 Dec | Payment-only test, question 4,000 tx/s for one hour | best minute 2,525.6 included; desk kaspad crashed twice | [storm page](history/storms/2026-12-01.md) |
| 20 Dec | `kaspad v2.3.0` limits, congestion, covenants, crash isolation (run with Grok Bot) | Findings 216–242 | [run page](history-of-runs/2026-12-20-v230-runs.md) |
| 20–21 Dec | BIOS `1846` / microcode `0x0133`, then Phases 1 to 5B (run with Grok Bot) | 3A-r3 1,051.2 tx/s mined; Phase 4 3,420,752 mined in 1 h; Phase 5B 2,050,417 mined with the 1,000,000-tx mempool cap reached (our desk node, not Pulse's count) | [run page](history-of-runs/2026-12-21-v230-phases-1-to-5b.md), Findings 243–254 |
| 21–22 Dec | `kaspad v2.3.0` Phase 6A–6C: covenants & bulk data at scale, fee wars, 3×20-min repeatability & 3-hour hold (run with Grok Bot) | 6A: `32 KB` `1.501 MB/s`, `ArgentTicket` `1,161.89 tx/s`; 6B: fee wars `99.96%` flip; 6B-scale: `3×20m` repeatability (`2.07M` mined); **6C 3-hr hold**: **`13.20M` mined (`1,222.23 tx/s` = `805.65` P2PK + `399.78` 6 rails, `4.11–4.22M g/s` = `82.2–84.3%`, `0` rej, `0` crashes)** (our desk node, not Pulse's count) | [run page](history-of-runs/2026-12-21-v230-phase6-covenants-at-scale.md), [Finding 256](FINDINGS.md#finding-256--tn10-v230-phase-6a-individual-rail-ceilings-at-scale-32-kb-bulk-packing-sweet-spot-1501-mbs-covenants-up-to-116189-txs-mined--kip-9-storage-mass-cliff-2026-12-21-evidence-a--run-with-grok-bot), [Finding 257](FINDINGS.md#finding-257--tn10-v230-phase-6b-10-minute-sustained-all-6-rails-stability-64399-txs-356m-gs--711-of-10-bps-mass-ceiling-0-rejects--multi-rail-fee-market-wars-proving-sompig-priority-flip-2026-12-21-evidence-a--run-with-grok-bot), [Finding 258](FINDINGS.md#finding-258--tn10-v230-phase-6b-scale-true-simultaneous-6-rail-l1-dag-saturation-knee-399436m-gs--8087-of-50m-gs--320-minute-repeatability-r1-vs-r3-within-3442-207m-mined-in-60-min-0-crashes-2026-12-21-evidence-a--run-with-grok-bot), [Finding 259](FINDINGS.md#finding-259--tn10-v230-phase-6c-3-hour-sustained-hold-of-all-6-rails--800-txs-p2pk-congestion-13200761-mined--122223-txs-80565-txs-p2pk-39978-txs-6-rails-411422m-gs--822843-0-rejects-0-crashes-2026-12-2122-evidence-a--run-with-grok-bot) |
| 22 Dec | `kaspad v2.3.0` Phase 7: single-lane open lineage and hash fan-in during a live mixed rail (run with Grok Build) | `92/92` covenant txs mined; fan-in `N=18` fork `151,896 g`, Join sigscript `9,447 B`; 15-min rail `1,056,157` mined (`1,172.89 tx/s`). Phase 6 benchmarks unchanged (`1,222.23 tx/s` 3-hour hold stays) | [run page](history-of-runs/2026-12-22-v230-phase7-under-load.md), [playbook](docs/2026-12-22-phase7-covenants-under-load.md), Findings 260–261 |
| 22 Dec | `kaspad v2.3.0` Phase 7 scale: shard waves and repeated open lineage on the saturated rail (run with Grok Build) | `373/373` covenant txs mined; settle wave `690–1,477 ms` at `S = 1…16`; 20-min rail `1,423,795` mined (`1,185.94 tx/s`). Phase 6 benchmarks unchanged (`1,222.23 tx/s` 3-hour hold stays) | [run page](history-of-runs/2026-12-22-v230-phase7-scale.md), [playbook](docs/2026-12-22-phase7-scale.md), Finding 262 |
| 22 Dec | Plan only: quiet, one-fee six-rail hour, quiet (`21:00–22:40` UTC). Not a result | No new count. Six rails at `200 sompi/g` for the middle hour. Published ceilings stay | [plan](docs/2026-12-22-quiet-load-quiet.md) |
| 22 Dec | Quiet / one-fee six-rail hour / quiet (run with Grok Build). Result of that plan | `2,816,840` mined non-coinbase (`782.32 tx/s`); ours `766.29 tx/s`. Estimated mass `2.980M g/s` (`59.60%`). Agenc submitted `0`. Fifteen ordinary payments. Not a new ceiling (`1,222.23 tx/s` 3-hour hold stays) | [run page](history-of-runs/2026-12-22-v230-quiet-load-hour.md), Finding 263 |
| 23 Dec | Plan only: the same six rails as the 22 Dec hour, `03:00–06:00` UTC, with about `100,000` payments on top at five fee rates. Not a result | No new count. Rails at `200` sompi/g. Payment rates `100`, `200`, `500`, `1,000`, `2,000` sompi/g. Published ceilings stay | [plan](docs/2026-12-23-fee-competition.md) |
| 23 Dec | Five short six-rail rounds with `108,023` payments on top (run with Grok Build). Result of that plan | Five clocks, `794,002` mined non-coinbase across them. Not a rate and not a new ceiling (`1,222.23 tx/s` 3-hour hold stays). Window closed `06:00` UTC. Payment ids off the repo | [run page](history-of-runs/2026-12-23-v230-fee-rounds.md), Finding 264 |
| 23 Dec | 90-minute six-rail hold at a higher lane count, no payments on top (run with Grok Build) | `4,354,688` mined non-coinbase (`806.30 tx/s`); ours `790.66 tx/s`. Estimated mass `3.462M g/s` (`69.24%`). Not a new ceiling (`1,222.23 tx/s` 3-hour hold stays). Ids off the repo | [run page](history-of-runs/2026-12-23-v230-scale-hold.md), Finding 265 |
| 23 Dec | 90-minute scale rails plus a thin sender (run with Grok Build) | `5,029,320` mined non-coinbase (`931.36 tx/s`); ours `824.08 tx/s` (`755.76` six rails + `68.32` sender). Estimated mass `3.497M g/s` (`69.94%`). Not a new ceiling (`1,222.23 tx/s` 3-hour hold stays). Ids off the repo | [run page](history-of-runs/2026-12-23-v230-flood-hold.md), Finding 266 |
| 25 Dec | TN10 teardown and TN14 cutover (run with Grok Bot). Not a load run | Desk and mini TN14 nodes synced on `v2.3.0-tn14.1`; `STP Desk` miner 11.60–11.73 Mhash/s (8 threads), `STP Mini` miner 1.39–1.49 Mhash/s (2 threads). Elevated TN10 node and miner still running on the mini PC | [cutover log](history-of-runs/2026-12-25-tn14-cutover.md) |
| 25 Dec | TN14 `pq` study of `OpWotsC` and `OpSphincs` (cross-log from `kaspa-ots-note`, not a TN10 run) | Live isolated TN14: 1-input `OpWotsC` 27.64 ms; unpatched `Shake192f` 750.00 ms (1.33 BPS) vs local repricing patch 31.91 ms (31.37 BPS, 0.00 s lag); 94 B hybrid vault live on stock TN14; merged PR #1214 (`045eb46a`) verified 18.45–26.40 ms across all 12 sets (34.31 BPS) + 56k-case `slh-dsa` & 54k-case `OpWotsC` audits (0 panics) + live `OpSigHash` 348.85 ms consensus DoS on `045eb46a`. Not a TN10 result | [note](history-of-runs/2026-12-25-tn14-pq-wots-sphincs-study.md) |
| 24 Dec | Aborted 12-hour rails, and two node aborts (run with Grok Build). Not a result | Clock stopped at minute `416` of `720`. Desk and Mini `v2.3.0` processes aborted on the mempool byte check. The link was checked and was up. The overshoot after eviction is unexplained. Not a new ceiling (`1,222.23 tx/s` 3-hour hold stays) | [run page](history-of-runs/2026-12-24-v230-rails-12h-aborted.md), Findings 267 and 268 |
| 24 Dec | 12-hour rails restarted, with a low extra rail (run with Grok Build). Start only, clock still open | Same 80 percent rails from `08:29:54` to `20:29:54` Brussels. The clock is the stop. At `09:28` a low slice of the kaspa-ots-note load (`2` flood, `1` swap, `1` mint analog, `pipe = 1`, `200 sompi/g`). No rate kept. Estimate at minute `346`, not a count: about `24,510,000` non-coinbase if that pace held. The byte assert can still stop it. Not a new ceiling (`1,222.23 tx/s` 3-hour hold stays) | [start](history-of-runs/2026-12-24-v230-rails-12h-restart.md), Finding 269 |
| 24 Dec | Repeat 12-hour rails aborted at minute 597 (run with Grok Build). Not a result | Desk `v2.3.0` aborted at `18:27:54.969` on the same byte check. The line includes the new transaction: over by `143,961` bytes at about `6,000` transactions. Make-room-or-reject did neither. The Mini had no outage. Partial `20,347,381` non-coinbase is not a rate. Not a new ceiling (`1,222.23 tx/s` 3-hour hold stays) | [abort](history-of-runs/2026-12-24-v230-rails-12h-repeat-abort.md), Finding 270 |
| 14 Sep – 21 Dec | Full synthesis of all runs (not a new run) | Findings 1–254 on one page: eras, conclusions, open questions, logging audit | [synthesis](history-of-runs/2026-12-21-tn-master-full-synthesis.md), [Finding 255](FINDINGS.md#finding-255--full-tn-master-synthesis-14-sep-to-21-dec-2026-findings-1254-not-a-new-run-evidence-a-for-cited-run-numbers-hypothetical-outlook-marked-as-such--grok-bot) |

## Map

```
tn-master/
  README.md                 this page
  WHAT-WHY-HOW.md           what we test, why, how
  METRICS.md                TPS vs tx/s: one vocabulary, Kaspa Pulse's counter, base load
  FINDINGS.md               numbered findings, each with a label and a source
  PLAYBOOK.md               current pre-run playbook (from pre-run 9, plus lessons)
  ADVICE-TO-DEVELOPERS.md   what we would tell a builder, from what we saw
  history-of-runs/          every run, one index; the folder for all new run reports
  history/storms/           legacy name for runs to 3 Dec (called storms then), kept for links
  history/                  MASTER.md (every run), TIMELINE.md, storms/ (one page per run)
  credits/                  KASPA-PULSE.md (every input and what we changed), kaspa-pulse/ (his counts)
  repos/                    INDEX.md (every run repo), RENAME-LOG.md (old -> new names)
  docs/                     playbooks and reference: NEURON.md, LESSONS.md, OPEN-QUESTIONS.md (20 Dec reports stay here)
  docs/PUBLIC-NODE.md       public-node playbook (paste on the small PC)
```

| Page | What |
|---|---|
| [WHAT-WHY-HOW.md](WHAT-WHY-HOW.md) | What a run is, why we run them, how (nodes, senders, clock, counting) |
| [METRICS.md](METRICS.md) | One vocabulary for tx/s; Kaspa Pulse's "accepted in blocks" counter; base load |
| [FINDINGS.md](FINDINGS.md) | Numbered findings with labels and sources |
| [PLAYBOOK.md](PLAYBOOK.md) | Current playbook for the 11.11 rehearsal and later pre-runs |
| [ADVICE-TO-DEVELOPERS.md](ADVICE-TO-DEVELOPERS.md) | Fees, re-broadcast, coin selection, measuring |
| [history/MASTER.md](history/MASTER.md) | Every run, oldest first (moved here from tn10-storm-2026-10-10) |
| [history/TIMELINE.md](history/TIMELINE.md) | One line per day |
| [history/storms/](history/storms/README.md) | One page per run (legacy folder name) |
| [history-of-runs/](history-of-runs/README.md) | One index of every run, newest first, including the 20–21 Dec v2.3.0 runs (Grok Bot) |
| [credits/KASPA-PULSE.md](credits/KASPA-PULSE.md) | Kaspa Pulse: every input and what we changed |
| [repos/INDEX.md](repos/INDEX.md) | Every run repo: name, old name, date, class, visibility (incl. the [mint-rush plan](https://github.com/STP-KAS/tn10-storm-plan-mint-rush)) |
| [repos/RENAME-LOG.md](repos/RENAME-LOG.md) | The 11 Oct 2026 renames |
| [docs/NEURON.md](docs/NEURON.md) | Every run repo is indexed here the day it is created, and locked here the hour the clock closes |
| [docs/LESSONS.md](docs/LESSONS.md) · [docs/OPEN-QUESTIONS.md](docs/OPEN-QUESTIONS.md) | Operations lessons; what still needs testing |
| [docs/PUBLIC-NODE.md](docs/PUBLIC-NODE.md) | Playbook: a public TN10 peer and a few CPU miner threads. Paste it on the small PC |
| [tn10-lowio-1148-notes](https://github.com/STP-KAS/tn10-lowio-1148-notes) | Notes on rusty-kaspa PR #1148 (lowio preset): diff read, risks, A/B test (FINDINGS 18) |

Counts only. No IP, host, port, key, seed, txid or wallet address on these pages. Public TN10 node names are allowed.

---
