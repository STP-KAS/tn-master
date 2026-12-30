> **Experimental only. Not a product.**
>
> Do not use wallet integrations on this GitHub. STP remains a clown. [DISCLAIMER.md](DISCLAIMER.md)

> **Experimental. We are just trying this.** [Disclaimer](DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

# tn-master: Kaspa testnet load runs, one map

This repository is the index for our Kaspa testnet load tests — starting on Testnet-10 (`TN10`, 18 Sep – 24 Dec 2026) and continuing on Testnet-14 (`TN14`, 25 Dec 2026 onward). We push multi-host transactions, covenants, payloads, and post-quantum opcodes against our own synced `kaspad` nodes and count what the chain actually mines (Evidence A). This repo holds no raw data; it maps every run, finding, and rule.

---

## Site Map

```text
tn-master/
  README.md                 this landing page and site map
  DISCLAIMER.md             experimental framing, Storm parameter, certainty labels
  docs/
    STANDING-RULES.md       our 24 operational standing rules (start here)
    NEURON.md               run-indexing protocol ("every neuron uploads")
    LESSONS.md              operational lessons learned
    OPEN-QUESTIONS.md       what still needs testing
    PUBLIC-NODE.md          public testnet peer + modest CPU miner playbook
    TN14-CAMPAIGN-PLAN.md      active TN14 target-oriented campaign plan (sequence + why)
    2026-12-26-tn14-sequencer-liveness-intent.md   active TN14 test program
    2026-12-21-kaspa-sequencing-study.md           narrow sequencing study
    2026-12-20-tn10-v230-field-report.md           v2.3.0 live field report
    drafts/                 six morning draft studies, 27 Dec 2026 (ideas, not runs)
  history-of-runs/          newest-first index and all new run reports (TN14 + Dec TN10)
  history/                  TN10 chronological archive (MASTER.md, TIMELINE.md, storms/)
  credits/                  Kaspa Pulse attribution and independent external counts
  pushback-review/          review of 34 pushbacks (O1–O34), re-read 15 Nov 2026
  repos/                    INDEX.md (every run repo) and RENAME-LOG.md
  FINDINGS.md               numbered findings with certainty labels and sources
  METRICS.md                tx/s vocabulary, Evidence A, Kaspa Pulse counter, base load
  RECAP.md                  ordered index of the 18 Sep – 15 Nov 2026 TN10 rows (1–99)
  WHAT-WHY-HOW.md           what a run is, why we run them, and how we measure
  PLAYBOOK.md               pre-run playbook
  OBSERVED-FOR-DEVELOPERS.md  raw observations from pre-run 9 onward
  ADVICE-TO-DEVELOPERS.md   practical notes for builders (fees, coin selection, measuring)
```

### Quick Navigation

| Section / Folder | Start Here | What's Inside |
| --- | --- | --- |
| **Rules & Disclaimer** | [docs/STANDING-RULES.md](docs/STANDING-RULES.md) · [DISCLAIMER.md](DISCLAIMER.md) | All 24 operational standing rules, Storm operating parameter, testnet-only scope, Evidence A, certainty labels |
| **Active & Recent Runs** | [history-of-runs/README.md](history-of-runs/README.md) | Single newest-first index for all TN14 and December TN10 run reports |
| **Docs & Playbooks** | [docs/TN14-CAMPAIGN-PLAN.md](docs/TN14-CAMPAIGN-PLAN.md) · [docs/2026-12-26-tn14-sequencer-liveness-intent.md](docs/2026-12-26-tn14-sequencer-liveness-intent.md) · [docs/NEURON.md](docs/NEURON.md) · [docs/LESSONS.md](docs/LESSONS.md) | Current TN14 intent, run protocol, lessons, open questions ([docs/OPEN-QUESTIONS.md](docs/OPEN-QUESTIONS.md)), public node setup ([docs/PUBLIC-NODE.md](docs/PUBLIC-NODE.md)), sequencing study ([docs/2026-12-21-kaspa-sequencing-study.md](docs/2026-12-21-kaspa-sequencing-study.md)), field report ([docs/2026-12-20-tn10-v230-field-report.md](docs/2026-12-20-tn10-v230-field-report.md)) |
| **Draft studies (27 Dec 2026, 29 Dec 2026)** | [docs/drafts/README.md](docs/drafts/README.md) | Six logged drafts and random ideas from the morning voice note, plus Draft 07, Draft 08, and Draft 09 on 29 Dec. Structural fees, an extra internet layer, mined KAS and Kaspa Dollar, mint timing, a cross-OS super-app, and Project Staghunt. Draft 08 checks the miners page again in Q1 2037. Draft 09 is a picture of plug and play, benchmarked by Kaspa core if they want it. Ideas for study. Not runs, not advice, not Kaspa core. |
| **Findings & Metrics** | [FINDINGS.md](FINDINGS.md) · [METRICS.md](METRICS.md) · [WHAT-WHY-HOW.md](WHAT-WHY-HOW.md) | Numbered findings, Evidence A counting rules, 2-minute TN10 synthesis ([history-of-runs/2026-12-21-tn-master-full-synthesis.md](history-of-runs/2026-12-21-tn-master-full-synthesis.md)) |
| **Developer Notes** | [OBSERVED-FOR-DEVELOPERS.md](OBSERVED-FOR-DEVELOPERS.md) · [ADVICE-TO-DEVELOPERS.md](ADVICE-TO-DEVELOPERS.md) · [PLAYBOOK.md](PLAYBOOK.md) | Builder notes on fees, re-broadcast, coin selection, and measuring; PR `#1148` notes ([tn10-lowio-1148-notes](https://github.com/STP-KAS/tn10-lowio-1148-notes)) |
| **History (TN10 Archive)** | [history/TIMELINE.md](history/TIMELINE.md) · [history/MASTER.md](history/MASTER.md) · [history/storms/](history/storms/README.md) | Legacy TN10 archive (called "storms" until 3 Dec 2026; folder names kept for link stability) |
| **Repo Index & Recap** | [repos/INDEX.md](repos/INDEX.md) · [RECAP.md](RECAP.md) · [repos/RENAME-LOG.md](repos/RENAME-LOG.md) | Every historical run repo, class, status, and rename log |
| **Credits** | [credits/KASPA-PULSE.md](credits/KASPA-PULSE.md) | Kaspa Pulse attribution, external node counts, and every change we made from his feedback |
| **Pushback Review** | [pushback-review/](pushback-review/README.md) | Read-only audit of 34 pushbacks (`O1–O34`), re-read 15 Nov 2026 |

---

> ## Thank you, Kaspa Pulse ([@gokugalax](https://x.com/gokugalax), [kaspapulse.com](https://kaspapulse.com))
>
> Since 4 Oct 2026 Kaspa Pulse has counted our runs from the outside, on his own two nodes, and he shaped how we run and count them. These pages rest on his work:
>
> - **The node-dead rule.** A sender stops when its node is dead (RPC failing, not synced, lag over 60 s, or DAA still for 30 s); a failed submit is a reject, never "sent". He spotted our senders firing at a dead node on 9–10 Oct.
> - **The chain count right after END,** on non-archival nodes, before pruning removes the blocks. Every run since 10 Oct has a COUNT step because of him.
> - **The "accepted in blocks" counter:** independent counts by Kaspa Pulse — accepted in block counts on two external nodes, per UTC minute, by block time. It is the cross-check for every headline here ([METRICS.md](METRICS.md)).
> - **The base-load figure:** TN10 carries about **56 tx/s** of base load. Every network count on these pages includes it.
>
> Every input he gave and what we changed: **[credits/KASPA-PULSE.md](credits/KASPA-PULSE.md)**.

---

## Key runs and milestones

Newest first for active TN14 runs, followed by the TN10 milestone archive. Full index: **[history-of-runs/README.md](history-of-runs/README.md)**. Earlier 18 Sep – 15 Nov 2026 per-run headlines: [history-of-runs/storm-headlines-2026-09-18-to-11-15.md](history-of-runs/storm-headlines-2026-09-18-to-11-15.md). Counters differ across eras — read [METRICS.md](METRICS.md) before comparing rows.

### Active TN14 Milestones (25–26 Dec 2026)

| When | What | Verified Result (Evidence A) | Report |
| --- | --- | --- | --- |
| 26 Dec | TN14 Wave 2 — v1 mass probe & uniform `all-25x` collision reduction (`Tune-4A..6`, 3 hosts, Grok Bot + Grok Build cross-audit) | `Tune-6` (300 s): **`2,589.07 tx/s`** (`776,722` mined, dup share cut `14.39% → 10.19%`, `0` reorgs, `0` reds, `0`-tx dual-node diff); `Tune-4A` (120 s): **`2,637.30 tx/s`** (peak 10 s `3,261.70 tx/s`) | [run page](history-of-runs/2026-12-26-tn14-v1-mass-and-collision-tuning.md) |
| 26 Dec | TN14 Wave 1 — 3-machine max-TPS tuning (`Tune-1..3`, Grok Bot + Grok Build Round 8 cross-audit) | `Tune-3` (300 s): **`2,374.74 tx/s`** (`712,423` mined, `0` reorgs, `0`-tx Desk/Mini diff) | [run page](history-of-runs/2026-12-26-tn14-max-tps-tuning-3machine.md) |
| 26 Dec | TN14 Track A Stage 8 — 75-min sustained 26 mixed rails + PQ opcodes (Grok Bot + Grok Build cross-audit) | **`1,424,195`** mined non-coinbase txs, `0` crashes, `0` reorgs | [run page](history-of-runs/2026-12-26-tn14-track-a-stage8-sustained-75m.md) |
| 25 Dec | TN14 at-scale multi-rail, covenant & PQ run + TN14 cutover (Grok Bot) | `869,304` mined txs, `272.532 MB` payloads, `0` reds, `0` crashes; `OpWotsC` / `OpSphincs` PQ study cross-logged | [at-scale](history-of-runs/2026-12-25-tn14-at-scale-stress-run.md) · [cutover](history-of-runs/2026-12-25-tn14-cutover.md) · [PQ study](history-of-runs/2026-12-25-tn14-pq-wots-sphincs-study.md) |

### TN10 Milestone Archive (18 Sep – 24 Dec 2026)

| When | What | Number (counter) | Analysis |
| --- | --- | --- | --- |
| 24 Dec | `v2.3.0` 12-hour rails aborts (Findings 267–270, Grok Build) & mempool byte-cap root-cause + patch verification (Grok Bot) | Mempool byte-cap panic reproduced and patched (`53/53` tests) | [investigation](history-of-runs/2026-12-24-v230-mempool-byte-cap-investigation.md) · [abort](history-of-runs/2026-12-24-v230-rails-12h-repeat-abort.md) |
| 22–23 Dec | `v2.3.0` Phase 7 covenants under load, fee-competition rounds, and 90-min scale holds (Findings 260–266, Grok Build) | `5,029,320` mined (`931.36 tx/s` in 90-min flood hold); `373/373` covenant txs mined under load | [Phase 7](history-of-runs/2026-12-22-v230-phase7-under-load.md) · [flood hold](history-of-runs/2026-12-23-v230-flood-hold.md) |
| 21–22 Dec | `v2.3.0` Phase 6A–6C covenants & bulk data at scale, fee wars, 3-hour hold (Findings 256–259, Grok Bot) | **6C 3-hr hold:** `13,200,761` mined (`1,222.23 tx/s`, `82.2–84.3%` mass, `0` rejects, `0` crashes) | [run page](history-of-runs/2026-12-21-v230-phase6-covenants-at-scale.md) |
| 20–21 Dec | `v2.3.0` Phases 1–5B after BIOS `1846` / microcode `0x0133` + full TN10 synthesis (Findings 216–255, Grok Bot) | Phase 4: `3,420,752` mined in 1 h; Phase 5B: `2,050,417` mined at `1,000,000`-tx mempool cap | [Phases 1–5B](history-of-runs/2026-12-21-v230-phases-1-to-5b.md) · [synthesis](history-of-runs/2026-12-21-tn-master-full-synthesis.md) |
| 10 Nov – 1 Dec | Pre-runs 1–49 of the rehearsal + 1 Dec payment-only test | One result per pre-run; 1 Dec best minute `2,525.6` included | [pre-runs](history/storms/2026-11-11-prerun.md) · [1 Dec](history/storms/2026-12-01.md) |
| 18 Sep – 8 Nov | Early TN10 storms: farm mining, vprogs, box L1–L4, Friday night run, flat-out clock, covenant families, rehearsal | Box L1–L4: `58.9M` included (`4,253 tx/s` best minute); 11 Oct: `2,833.1 tx/s` mean; 8 Nov: `3,006.8 tx/s` over `2,700 s` | [history/TIMELINE.md](history/TIMELINE.md) · [headline table](history-of-runs/storm-headlines-2026-09-18-to-11-15.md) |

---

Counts only. No IP, host, port, key, seed, txid, or wallet address on these pages. This page does not arm a run.

---

> **Standard disclaimer.** This GitHub, not the topic above.
>
> Intentions are good; thought process is questionable. STP remains delusional. Si vis pacem, para bellum.
>
> Intern at https://sixpack.wtf/  
> X: https://x.com/StppStp · GitHub: https://github.com/STP-KAS
