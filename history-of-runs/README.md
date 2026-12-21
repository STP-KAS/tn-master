> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# History of runs

One index for every TN10 run we logged, newest first. Older pages stay where they were ([../history/](../history/README.md), [../history/storms/](../history/storms/README.md)) so existing links keep working. This page does not arm a run.

## Where run reports live

Our runs from 18 Sep to 3 Dec 2026 were first called "storms", so [../history/storms/](../history/storms/README.md) keeps that folder name and the `tn10-storm-…` repo names stay as they are, so links do not break. From now on, `history-of-runs/` is the single folder for all new run reports, and [../docs/](../docs/NEURON.md) is kept for playbooks and reference pages ([LESSONS.md](../docs/LESSONS.md), [NEURON.md](../docs/NEURON.md), [PUBLIC-NODE.md](../docs/PUBLIC-NODE.md) and similar). The 20 Dec 2026 reports already in `docs/` stay there for link stability.

## 1. `kaspad v2.3.0` desk runs, 20–21 Dec 2026 (run with Grok Bot)

**Start here:** [full synthesis, 14 Sep – 21 Dec 2026](2026-12-21-tn-master-full-synthesis.md) (Finding 255, not a new run).

These were run with Grok Bot, which operates differently from Grok Build. Windows 11 Pro desk host (`i7-13700K`), our own local TN10 `kaspad v2.3.0` node. Times are Brussels local time.

| Date | What | Findings | Page |
|---|---|---|---|
| 2026-12-21 (evening) | Phase 6: Covenants & bulk data at scale — 6A isolated ceilings (`32 KB` `1.501 MB/s`, `ArgentTicket` `1,161.89 tx/s`, `AmmPool` `820.70 tx/s`, `CovTTT` `747.22 tx/s`), 6B 10-min all-6-rails & fee wars (`99.96%` flip), and 6B-scale saturation probes + 3×20-min repeatability (`3.86–4.36M g/s` = `77–87%` of `5.0M g/s`, `R1` vs `R3` within `3.4–4.2%`, `2.07M` mined in 60 min, `0` crashes) | 256–258 (6C 3-hr hold next) | [2026-12-21-v230-phase6-covenants-at-scale.md](2026-12-21-v230-phase6-covenants-at-scale.md) |
| 2026-12-20 (evening) to 2026-12-21 | BIOS `1846` / microcode `0x0133` stability checks, then mixed-workload Phases 1, 2, 3A, 3A-r2, 3A-r3, 3B, 3C, 4, 5 and 5B | 243–254 | [2026-12-21-v230-phases-1-to-5b.md](2026-12-21-v230-phases-1-to-5b.md) |
| 2026-12-20 | `v2.3.0` protocol limits, congestion and covenant runs, crash isolation and forensic symbolization | 216–242 | [2026-12-20-v230-runs.md](2026-12-20-v230-runs.md) |

Full detail: [consolidated field report, Sections 1–21](../docs/2026-12-20-tn10-v230-field-report.md) and [FINDINGS.md](../FINDINGS.md). Mined counts on these days are from our own desk node. Not Pulse's count.

## 2. Earlier TN10 runs, 18 Sep – 3 Dec 2026

- [storm-headlines-2026-09-18-to-11-15.md](storm-headlines-2026-09-18-to-11-15.md): best number per run with its counter and repo (moved from the landing page).
- [../history/MASTER.md](../history/MASTER.md): every run, oldest first.
- [../history/storms/](../history/storms/README.md): one page per run, with previous/next links.
- [../history/TIMELINE.md](../history/TIMELINE.md): one line per day, each linked to its run page, repo or record.
- [../RECAP.md](../RECAP.md): every index row, in index order.
- [../repos/INDEX.md](../repos/INDEX.md): every run repo.

Counters differ between periods; read [../METRICS.md](../METRICS.md) before comparing numbers.
