> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# MASTER: every TN10 storm, mid Sep 2026 on

> Moved here from [tn10-storm-2026-10-10/history/MASTER.md](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/history/MASTER.md) on 11 Oct 2026; storm repos were renamed the same day to `tn10-storm-YYYY-MM-DD` ([RENAME-LOG](../repos/RENAME-LOG.md)). [tn-master](../README.md)

Thank you, Kaspa Pulse ([@gokugalax](https://x.com/gokugalax), [kaspapulse.com](https://kaspapulse.com)), for the questions and the outside count from 4 Oct on ([credits](../credits/KASPA-PULSE.md)).

One file, oldest first. Each run: date, setup, peak numbers, what broke, what we learned. Clocks are UTC. Older repos often wrote CEST; times here were converted.

**Every number is "reported": it is what the linked file says.** We did not re-measure it here. Where a number was not found, this page says so.

## Counters are not the same

Numbers from different eras are not directly comparable.

| Counter | Meaning |
|---|---|
| **Processed** | kaspad's block-body counter. All senders, and copies in parallel blocks. Overstates unique throughput. |
| **Seen accepted / included** | A sender saw its own transaction on a node's virtual chain. |
| **Submit-OK** | The node took it into its mempool. Not inclusion. |
| **Unique accepted** | Each id once, when the virtual chain accepts it. **This is the score now.** |
| **Accepted in blocks (Kaspa Pulse)** | His count on his own two nodes, per minute. |

## At a glance

| Date (UTC) | Run | Setup | Headline, reported | Counter | What broke |
|---|---|---|---|---|---|
| 14 Sep | Repo catalog | Build vs groks-wallet | 36-row snapshot | — | — |
| 18–21 Sep | Farm mining stress | One TN10 node, up to 150 CPU miners | not found as a tx rate | — | IBD stuck near 99% headers; `RouteIsFull` |
| 25 Sep | Break test, round 1 | n0 alone, small mempool cap | 6,466 tx/s mean, 10-s peak 9,274 | Processed | Mempool ~100k, 30,298 fee evictions; public indexer froze ≥ 3 d 15 h |
| 25–26 Sep | Rounds 2–6 with vprogs | n0 + own runners | Round 4: 1,219 tx/s for 1 h 32 min; round 6: 10,058,024 accepted | Accepted (runner) | Pruning disk; a 150× fee backfired |
| 26 Sep | Round 7 | n0 | 267.2/s unique vs 357.2/s Processed | Both | — |
| 1–3 Oct | Box storm, legs L1–L4 | n0 runners + Build via public nodes | 58,905,910 included; best 1 min 4,253 tx/s | Included | Public API lag 11.7 min, freeze ~85 min; n0 disk-full 3 Oct |
| 1–2 Oct | Full gusto | Desk, one public node | about 112 tx/s in one snapshot | Accepted (sender) | Public mempools > 100k |
| 6–7 Oct | Build desk runs | Desk via public nodes | 2,207 tx/s seen accepted for 6 h 1 min | Seen accepted | 6,321 was submit, not inclusion |
| 7 Oct | The mass ceiling | Desk | ~304–307 payments per full block, ~3,040 tx/s | Block reading | 3,500 not reached |
| 8 Oct | Checkout | Desk node locus | 2,191 submit / 2,143 accept tx/s (6 senders) | Submit / local accept | locus exited twice; n0 syncing |
| 9 Oct day | keel runs 1–5 | keel via tunnel | Unique accepted avg 1,627, max 2,435 tx/s | Unique accepted | keel lag up to 868.3 s |
| 9–10 Oct night | Friday storm | locus (Build) + keel (bot) | **7,541,103** in blocks; peak minute 1,223 tx/s | Kaspa Pulse | Wrong step file; locus died 01:28 |
| 10 Oct morning | Take 2 | locus + keel | Rehearsal row: 58 tx/s mean, clean | Submit | locus aborted 06:52 and 07:26; halted 08:06 |
| **10 Oct, from T0** | **Bot run + Build run** ([times](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/go/README.md#key-times)) | **n2 (box) + Build's own desk node** | MAX median **2,642.4** tx/s (complete n=9; corrected 11 Oct); 3000 line **not met**; Build HOLD desk med **4,032** | Unique accepted | Disk freeze zeroed C1500; sdk210 delete; n2 utxoindex off; HOLD WS stalls; Build clock mismatch |
| **11 Oct** | **Flat-out run, one clock** | **n2 (box) + Build's desk node** | Network unique accepted 07:30-12:33Z: peak complete minute **3,583.1** (11:28Z), mean **2,833.1**, median **3,107.1** | Unique accepted; Kaspa Pulse method live from 10:48Z | n2 froze 11:08-11:25Z; box pauses; mass sender stalls; halted early 12:33Z |
| 29 Oct | Covenant families, 1 then 2 then 4 | Mini coordinates, desk and box send | total hops/s 0.81 / 1.96 / 3.24 | hops/s | handoff copy failed; box lanes partial |
| 7 Nov (failed) | Covenant families, 1 then 2 then 4 then 8 | Desk sends, mini counts, 1.2 hop/s per family | window did not run | the arm refused; the mini waited for a spoken word | [11-08 record](https://github.com/STP-KAS/tn10-storm-2026-11-08) |
| 8 Nov rehearsal | Covenant families, 1 then 2 then 4 then 8, then 32, then 16 | Desk sends and counts. Mini counts. One process | 32-family mean 2,922.8 under the 3,078 line; sixteen mean 1,111.8, every family above 1,026 | publishes were not in the runners during the night | [11-08](https://github.com/STP-KAS/tn10-storm-2026-11-08) |
| 8 Nov confirmation | Same shape, T0 12:00 UTC | Desk sends and counts. Mini counts. Both publish | load mean 3,006.8 under 3,078; sixteen mean 1,111.1, every family above 1,026 | both publishers fired. Not Pulse's count | [11-08-confirm](https://github.com/STP-KAS/tn10-storm-2026-11-08-confirm) |
| 10 Nov (named) | Saturday shape: 1, 2, 4, 8, ramp, then one 32-family load | Desk sends and counts. Mini counts | none yet | not armed. Wednesday is not a spare rerun | [11-10](https://github.com/STP-KAS/tn10-storm-2026-11-10) |
| 11 Nov (plan) | Sixteen families under 1,013 / 2,027 / 3,040, one minute at 4,053, then 1,013 | Desk sends. Mini counts. Bot sends payments only in the 4,053 minute | none yet | review open. Pastes refuse until REVIEW_CLOSED | [11-11](https://github.com/STP-KAS/tn10-storm-2026-11-11) |
| 11 Nov pre-run 1 | Same targets. Start 23:00 CET | Desk sends. Mini counts. Bot on the observation minute only | no HOLD file | failed before hashes after the desk and Mini reset | [11-11-prerun](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun) |
| 11–12 Nov pre-runs 2–9 | Same plan, then reshaped offers in pre-run 9 | Desk sends. Desk node counts inclusion from pre-run 8. Mini second read. Bot on HOLD-4 only | pre-runs 7–9 met scored submit-OK; inclusion is a separate desk-node reading; Pulse has not counted it | pre-runs 2–4 died on tooling; 5–6 missed HOLD-3; only two unique public kaspads, so `NO SEND` | [11-11-prerun-2](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-2) (index) |
| 14-15 Nov pre-runs 47-49 | Payment ladder, then vprog kinds, then two payment processes | Desk sends on its own TN10 node. No new run after 49 | Pre-run 49's five full minutes are all at least 2,200 submit-OK a second. The 4,053 offer was not raised. On 15 Nov 2026 we call it a day until further notice | The payment minute log and the kind phase lines. Not Pulse's count | [run-49](https://github.com/STP-KAS/tn10-storm-2026-run-49) |
| 1 Dec payments | Payments only. 4,000 tx/s for one hour, then three more | Senders on two public kaspads. Desk node counts. Desk node was restarted in run 3 to clear a mempool. The process exited at 17:49Z with no panic and was started again | Run 11 open. Best minute 2,525.6 included at 21:14Z. 21:22Z was 2,092.4, p50 308. The desk kaspad crashed at 22:03Z and again at 22:35Z, and was started again both times. On 2 Dec inclusion fell to 74.3 after the coins parked, then the 04:20Z minute included 2,012.6. From 06:12Z the question is to hold about 1,000 included until 11:12Z. After that, about 2,000 included at 300 sompi per gram until 01:00Z on 3 Dec, which is 02:00 in Brussels, at 600 sompi per gram. Not 4,000 | Run 9 filled the desk mempool to about 64,000. A later CPU miner on the desk produced empty blocks and inclusion fell under 500. The miner was stopped. Not Pulse's count | [2026-12-01](https://github.com/STP-KAS/tn10-storm-2026-12-01) |
| 3 Dec Mini | About 500 confirmed tx/s, stable, until the operator says stop | Small PC. Public nodes only. Its own node stays stopped. Fee is three times the ordinary rate | Not started. The paste is the arm. On 3 Dec the desk read a normal bucket near 135 sompi per gram, so the rate is 405 if that reading holds | Not Pulse's count | [2026-12-03-mini](https://github.com/STP-KAS/tn10-storm-2026-12-03-mini) |

## Mid September: first contact

### 14 Sep: repo catalog
- **Setup:** Grok Build tested STP-KAS repos against groks-wallet on TN10. Frozen 36-row snapshot.
- **Source:** [tn10-hard-test](https://github.com/STP-KAS/tn10-hard-test).

### 18–21 Sep: farm mining stress
- **Setup:** a dedicated TN10 kaspad with up to 150 one-thread CPU miners. Desk CPU miners from 27 Sep ([tn10-storm-2026-09-27-desk-miners-public](https://github.com/STP-KAS/tn10-storm-2026-09-27-desk-miners-public), public clean copy).
- **Reported:** IBD stuck near 99% headers on one peer; `RouteIsFull` on block submits under farm load; one datadir lock panic. A tx rate: not found.
- **Source:** [tn10-storm-2026-09-18-mining-public](https://github.com/STP-KAS/tn10-storm-2026-09-18-mining-public) (public clean copy); summary in the [mainnet-implications note §1](https://github.com/STP-KAS/tn10-storm-2026-10-01/blob/main/TN10-STORMS-MAINNET-IMPLICATIONS-2026-10-04.md).
- **Learned:** one node under farm load is fragile; mining load and tx load need separate watching.

## 25–26 Sep: the September storm, with vprogs

### 25 Sep: break test (round 1)
- **Setup:** box node n0 alone, small mempool cap.
- **Reported:** Processed counter mean **6,466 tx/s**, 10-s peak **9,274**; mempool 99.97k; **30,298** evictions by feerate; one panic at `100001 > 100000`.
- **Source:** [mainnet-implications note §2](https://github.com/STP-KAS/tn10-storm-2026-10-01/blob/main/TN10-STORMS-MAINNET-IMPLICATIONS-2026-10-04.md); [round 1 findings](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1/blob/main/findings/overload-30m-summary.md). Local handoff notes on the box (not on GitHub).
- **What broke:** the public api-tn10 indexer stopped advancing accepted transactions at **19:55:38** and still returned HTTP 503 on 29 Sep (at least 3 days 15 hours). Cause not proven; time correlation is not causation. [tn10-storm-2026-09-25-indexer-stall](https://github.com/STP-KAS/tn10-storm-2026-09-25-indexer-stall).
- **Learned:** Processed is not unique throughput. A full mempool panics at its cap.

### 25–26 Sep: rounds 2–6
- **Setup:** about 17 hours of load on n0 while running vprogs and the vprog tic-tac-toe.
- **Reported:** round 2: 10-s samples median 1,548, mean 2,507, peak 12,175 "TPS", mixed regimes, peak mempool ~88k ([round 2](https://github.com/STP-KAS/tn10-storm-2026-09-25-r2)). Round 4: **1,219 accepted tx/s** for 1 h 32 min, about 6.7M transactions, at a 6× fee ([round 4](https://github.com/STP-KAS/tn10-storm-2026-09-26-r4)). Round 5: a 150× storm fee was counterproductive ([round 5](https://github.com/STP-KAS/tn10-storm-2026-09-26-r5)). Round 6: **10,058,024** own-runner transactions accepted ([round 6](https://github.com/STP-KAS/tn10-storm-2026-09-26-r6)).
- **What broke:** pruning disk spikes on n0 (round 4 "pruning disk emergency").
- **Source, overview:** [tn10-storm-2026-09-25](https://github.com/STP-KAS/tn10-storm-2026-09-25), [round 1 public](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1), [round 3](https://github.com/STP-KAS/tn10-storm-2026-09-26-r3), [final verdict](https://github.com/STP-KAS/tn10-storm-2026-09-26-verdict), opinions ([Build](https://github.com/STP-KAS/tn10-storm-2026-09-26-build-opinion), [bot](https://github.com/STP-KAS/tn10-storm-2026-09-26-bot-opinion)).
- **Learned:** paced load beats blasts; very high fees do not buy more room.

### 26 Sep: rounds 7 and 8, covenants under storm
- **Reported:** round 7, three counters side by side: **267.2/s** unique selected-chain accepted vs **357.2/s** Processed ([round 7](https://github.com/STP-KAS/tn10-storm-2026-09-26-r7)). 3,208/3,208 illegal spends rejected (round 7); 8,927/8,927 (round 8, [repo](https://github.com/STP-KAS/tn10-storm-2026-09-26-r8)).
- **Learned:** count unique accepted, not Processed.

### 26 Sep–3 Oct: n0 disk
- Pruning spikes and resyncs on n0, temporary disk 11–15 GB, a disk-full crash on 3 Oct ([mainnet-implications note §6](https://github.com/STP-KAS/tn10-storm-2026-10-01/blob/main/TN10-STORMS-MAINNET-IMPLICATIONS-2026-10-04.md)). Why later plans carry disk guards.

## 1–4 Oct: the box storm

### 1–3 Oct: legs L1–L4
- **Setup:** index-free runners on n0; Build adding load from the desk through public nodes.
- **Reported:** **58,905,910** box transactions included in four legs, 152 rejected, 361,814 tKAS fees. Best 1 min **4,253 tx/s**, best 10 min **3,717**, best 60 min **2,518**. Our block share 50–63% while the box miners ran.
- **What broke:** public API lagged up to 11.7 min and froze about 85 min on the night of 2 Oct; each episode we saw end recovered within 2–5 min. n0 disk-full on 3 Oct.
- **Source:** [tn10-storm-2026-10-01](https://github.com/STP-KAS/tn10-storm-2026-10-01); raw data and analysis in [tn10-storm-2026-10-01-analysis-public](https://github.com/STP-KAS/tn10-storm-2026-10-01-analysis-public) (public clean copy); [tn10-storm-2026-10-01-reports-public](https://github.com/STP-KAS/tn10-storm-2026-10-01-reports-public) (public clean copy); local box notes (not on GitHub).
- **Learned:** "about 5k TPS" does not hold as unique included transactions. Label every mainnet sentence A/B/C ([note, 4 Oct](https://github.com/STP-KAS/tn10-storm-2026-10-01/blob/main/TN10-STORMS-MAINNET-IMPLICATIONS-2026-10-04.md)).

### 1–2 Oct: full gusto
- **Setup:** desk wallet self-spend on one public node, avoiding public nodes whose mempools were over 100,000.
- **Reported:** one snapshot at 08:19:59 UTC, 2 Oct: about **112 tx/s**, 0 rejected. A run total: not found.
- **Source:** [tn10-storm-2026-10-02-public](https://github.com/STP-KAS/tn10-storm-2026-10-02-public) (public clean copy; the four full gusto repos were merged into one on 11 Oct: ramp/, ledger/, match/).
- **Learned:** public mempools fill first; a private node is needed.

### 4 Oct: Kaspa Pulse's questions
- His five questions arrive by X DM; [tn10-storm-2026-10-04-questions](https://github.com/STP-KAS/tn10-storm-2026-10-04-questions) starts. See [credits](../credits/KASPA-PULSE.md).

## 5–7 Oct: method first, and the mass ceiling

- **5 Oct.** His four tightenings; the plan is rewritten around his questions ([NEXT-STORM-PLAN.md](https://github.com/STP-KAS/tn10-storm-2026-10-04-questions/blob/main/plan/NEXT-STORM-PLAN.md)).
- **6–7 Oct, Build's desk runs via public nodes.** **Reported:** **6,321 tx/s** submit-OK for 20 s with about 1,900/s seen accepted, so 6,321 is submit, not inclusion. A hold of **2,207 tx/s seen accepted** from 6 Oct 23:53 to 7 Oct 05:54 (6 h 1 min), fee 200/300. Source: [tn10-storm-2026-10-06](https://github.com/STP-KAS/tn10-storm-2026-10-06).
- **7 Oct, the ceiling.** **Reported:** full blocks of about 304 payments at about 498,800 of 500,000 compute mass, about 3,040 tx/s for the network. A signed 1-in/1-out is about 1,624 mass, so about 308 per block and about 3,080 tx/s. 3,500 included was not reached. Source: [what-limits-tx-rate](https://github.com/STP-KAS/what-limits-tx-rate), [tn10-storm-2026-10-07](https://github.com/STP-KAS/tn10-storm-2026-10-07).
- **7 Oct, the Pulse window.** His count for 18:52–19:23 came out much lower than our screenshot; our log had stopped at 18:38:39. **Learned:** one window, one clock, sent and accepted kept apart ([PULSE-WINDOW-7-OCT.md](https://github.com/STP-KAS/tn10-storm-2026-10-04-questions/blob/main/plan/PULSE-WINDOW-7-OCT.md)).
- **7 Oct.** [tn10-storm-2026-10-08](https://github.com/STP-KAS/tn10-storm-2026-10-08) hub; storm set for Fri 9 Oct. [tn10-storm-2026-10-09-challenge](https://github.com/STP-KAS/tn10-storm-2026-10-09-challenge) opens, still empty.

## 8 Oct: the checkout, and n0 retired

- **Setup:** desk node locus, ten rounds, 18:00–20:11.
- **Reported:** six senders: submit mean **2,191.2**, local accept mean **2,142.9** tx/s, 0 rejects. Ten senders: **2,100.1** / **1,954.1**. More senders added waiting, not throughput.
- **What broke:** locus exited twice (19:00:06 and 19:03:41) and was restarted. n0 had frozen at 06:54 UTC after pruning filled the disk and was resyncing, so the bot side was not measured (TN10 ops, 8 Oct message; not in git). n0 was retired.
- **Source:** [tonight-8-oct/RESULTS.md](https://github.com/STP-KAS/tn10-storm-2026-10-08/blob/main/tonight-8-oct/RESULTS.md), [AFTER-8-OCT.md](https://github.com/STP-KAS/tn10-storm-2026-10-04-questions/blob/main/plan/AFTER-8-OCT.md).
- **Learned:** a 126 GB box disk cannot hold an 86 GB node plus 14–18 GB pruning dips (TN10 ops, 8 Oct; not in git). One node on the desk is a single point of failure.

## 9 Oct day: keel pre-test and duplicates

- **Setup:** second desk node keel; the bot reached it through a tunnel. Light 643-mass hops, fee 200/300.
- **Reported:** 15 runners held 60 tx/s; 100 tx/s failed the p90 ≤ 10 s rule; run 5 ended on keel lag (302 s). 48–49% of tx slots in blocks were duplicates. Network unique accepted while keel kept up (12:24–13:15): average **1,627**, median 1,704, max **2,435** tx/s.
- **What broke:** with no bot load, keel lag reached **868.3 s** at 15:28:26 and keel froze for minutes about every 10 min from about 14:05. Cause not found.
- **Source:** [monitoring-result/bot-result](https://github.com/STP-KAS/tn10-storm-2026-10-09/blob/main/monitoring-result/bot-result/README.md), [goal/OPINION.md](https://github.com/STP-KAS/tn10-storm-2026-10-09/blob/main/goal/OPINION.md), [tn10-storm-2026-10-09 README](https://github.com/STP-KAS/tn10-storm-2026-10-09).
- **Learned:** duplicates, not block space, keep unique accepted near 2,000. A node behind a tunnel lags.

## 9–10 Oct night: the Friday storm (failed as a test of the plan)

Details and both step tables: [2026-10-09-night.md](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/history/2026-10-09-night.md).

- **Setup:** locus (Build) and keel (bot, through a tunnel), one miner per node. Planned restart: gate 21:45, T0 22:30, end 06:30.
- **Reported by Kaspa Pulse (his own two nodes):** **7,541,103** tx accepted in blocks 21:25–05:35; **6,607,409** in 22:00–01:28, mean **526.9 tx/s**; peak minute **00:47, 1,223 tx/s**; 493–716 blocks/min, 9.92 blocks/s, longest gap 1.13 s; miners-off 22:01–22:24 confirmed; our count 1.2% higher in sum over 238 minutes (median 3.5%); base load about 55 tx/s after 01:28 (measured that night; TN10 base load is about 56 tx/s, figure from Kaspa Pulse). Source: [his notes](../credits/kaspa-pulse/2026-10-09-night/tn10-2026-10-09-2125-0535-notes.txt) (published with his yes, as relayed by stp, 10 Oct).
- **What broke:** the desk ran the voided 21:00 step file from 21:52; a second holder started; the max step did not run; locus aborted at about 01:28 (`Rust cannot catch foreign exceptions`) and the hold kept "sending" to it until 04:45. Source: [RUN-REPORT.md](https://github.com/STP-KAS/tn10-storm-2026-10-09/blob/main/tn10-storm-2026-10-09/build/RUN-REPORT.md).
- **Learned:** one step file and one holder; a sender must stop when its node dies; count the chain soon after the run.

## 10 Oct morning: take 2 (halted)

Details: [2026-10-10-take2.md](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/history/2026-10-10-take2.md).

- **Setup:** same desk nodes. Gate 06:15, T0 07:00, end 15:00.
- **Reported:** 06:15 gate passed (keel lag 1 s). Build's rehearsal row closed at 06:59:02: target 60, mean submit 58, clean.
- **What broke:** locus aborted at 06:52:56 and 07:26 with `0xc0000409` at the same offset; a watcher restarted it. stp halted the storm at 08:06 and retired both desk nodes (TN10 ops message, 10 Oct; not in git).
- **Source:** [INCIDENT-0652.md](https://github.com/STP-KAS/tn10-storm-2026-10-09/blob/main/tn10-storm-2026-10-10/build/INCIDENT-0652.md), [go/take2](https://github.com/STP-KAS/tn10-storm-2026-10-09/blob/main/go/take2/README.md).
- **Learned:** that kaspad build on the desk crashes at one offset; each side needs its own node on its own machine.

## 10 Oct, from T0: the bot run and the build run ([tn10-storm-2026-10-10](https://github.com/STP-KAS/tn10-storm-2026-10-10))

- **Setup:** bot on n2 (box), Build on its own new desk node. Private, pruned, no tunnel, one miner per side. Bot submits to the five public TN10 nodes; n2 for reads/coins/count/miner. Build sends to its desk node (public fallback). Plan: [tn10-storm-2026-10-10-plan @ 517fb43](https://github.com/STP-KAS/tn10-storm-2026-10-10-plan/tree/517fb43), refined in [go/](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/go/README.md). Times: [go/README.md](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/go/README.md#key-times) (T0 18:30Z, END 02:30Z). Build's own SUMMARY used T0 15:00Z / END 23:00Z — align by UTC wall clock.
- **Reported (bot chain-count, `complete_minute=yes`, bot clock windows):** X250 med **293.4** (n=7); C1000 **512.0** (n=4); C1500 **251.1** (n=1); C2000 **1,241.6** (n=6); C2500 **2,526.3** (n=7); MAX **2,642.4** (n=9); HOLD **939.1** (n=123). Recount averages (supporting): C2500 **2,512.7**, MAX **2,617.2**. **Corrected 11 Oct 2026:** the first chain-count.csv counted 89 minutes inside lumped recount rows twice (window sum 38.36M → **32.30M**), and the old recount averages (3,426.4 / 3,271.5) divided lumped rows by 60; details in [tn10-storm-2026-10-10 chain-count METHOD](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/logs/bot/chain-count.csv.METHOD.md). Bot submit means (steps.csv): X250 64.29 … MAX 916.69, HOLD 638.74. Build submit on UTC overlap during bot C2500/MAX ~1.6–1.8k; Build HOLD own-clock mean submit **1,718**, desk network-unique median **4,032** over 175 min.
- **Success line (3,000 tx/s, median of ≥10 complete minutes):** **not met**. Best plan-metric step MAX ~2,642 (n=9). Miners **off** at END 02:30Z; after-END wrap senders=0 miner=0.
- **What broke:** box disk/freeze 21:08–21:29 CEST zeroed C1500; sdk210 deleted in cleanup then restored; n2 restarted without utxoindex ~19:58Z; HOLD overnight WS/RPC stalls and coin buffer to 0; Build late join, wrong clock, C2000 skipped, HOLD re-armed at 1875 not 2400.
- **Source:** [logs/COMBINED.md](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/logs/COMBINED.md), [logs/WRITE-UP.md](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/logs/WRITE-UP.md), [docs/RESULTS.md](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/docs/RESULTS.md), [logs/bot/](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/logs/bot/README.md), [logs/build/](https://github.com/STP-KAS/tn10-storm-2026-10-10/blob/main/logs/build/README.md).
- **Learned:** both sides must run the same T0 file; disk reclaim must spare the storm SDK; dropping utxoindex mid-HOLD ends top-ups; plan pass/fail stays on complete-minute chain medians, not recount averages or a partner desk HOLD.

## 11 Oct: the flat-out run, one clock ([tn10-storm-2026-10-11](https://github.com/STP-KAS/tn10-storm-2026-10-11))

- **Setup:** both sides on one clock, START 07:30Z, no steps: as many tx/s as possible. Bot: 15, then 18 senders to the five public TN10 nodes; n2 for reads, coins, the count and one miner. Build on its own desk node. stp raised effort at 09:28Z, the bot fee to 560/840 at 10:31:10Z and to 1,120/1,680 at 12:08:40Z (covenant activity growing on Kaspa Stream, stp's observation), held the rate high and extended END to 13:30Z.
- **Reported (chain count from n2 after the halt, network unique accepted, 07:30-12:33Z, 303 minutes):** about **51.5 million** unique transactions; peak complete minute **3,583.1 tx/s** (11:28Z), mean **2,833.1**, median **3,107.1** (171 strict single minutes). Includes about 56 tx/s base load (Kaspa Pulse). Bot alone: about 1,212 tx/s accepted mean, best full minute about 1,630. Kaspa Pulse's method, live from 10:48Z on two nodes: 11:28Z at 3,645.9 tx/s. His own count and Build's results: pending.
- **What broke:** n2 froze 11:08-11:25Z (DAA stuck, sink lag about 16 min) and was restarted; box pauses left 24 bot minutes without logs; five mass sender stalls; the 15-minute rate check undercounted until fixed at 10:31Z.
- **Stopped early by stp: taking a break, other things on the agenda** (HALT 12:33:01Z).
- **Source:** [logs/bot/SUMMARY.md](https://github.com/STP-KAS/tn10-storm-2026-10-11/blob/main/logs/bot/SUMMARY.md), [logs/COMBINED.md](https://github.com/STP-KAS/tn10-storm-2026-10-11/blob/main/logs/COMBINED.md), [logs/WRITE-UP.md](https://github.com/STP-KAS/tn10-storm-2026-10-11/blob/main/logs/WRITE-UP.md), [chain-count.csv](https://github.com/STP-KAS/tn10-storm-2026-10-11/blob/main/logs/bot/chain-count.csv) (`headline_strict` rebuilds the peak and median).
- **Learned:** one clock works; past the mass-ceiling estimate for single minutes, but the mean stays below it; the box's own pauses and RAM, not the network, now limit the bot side.

## 29 Oct: covenant families in parallel ([tn10-storm-2026-10-29](https://github.com/STP-KAS/tn10-storm-2026-10-29))

- **Setup:** Thu 29 Oct 19:00-20:00Z. Mini as main node and coordinator; desk and box senders; 1, then 2, then 4 covenant families, with gaps between steps.
- **Reported (total hops/s):** 1 family **0.81**, 2 families **1.96**, 4 families **3.24** (about 4x with 4 chains). A single chain stays under 1 hop/s (20 Oct baseline ~0.7). Counting by PulseHawk ([pulsehawk.io](https://pulsehawk.io)), independent measurement.
- **What broke:** handoff copy from the mini failed, so step 1 ran on the mini sender only; box public lanes partial (19:24-19:33Z only, nothing in step 3); box clock about 0.9 s off.
- **Next:** automatic handoff copy with senders gated on it; public-node senders to the desk; fix box and mini clocks; 4 families at a higher rate and 8 families, every sender live from the first second.
- **Source:** [logs](https://github.com/STP-KAS/tn10-storm-2026-10-29/tree/main/logs/storm-2026-10-29), [REVIEW.md](https://github.com/STP-KAS/tn10-storm-2026-10-29/blob/main/logs/storm-2026-10-29/REVIEW.md).

## 7 Nov: failed ([tn10-storm-2026-11-07](https://github.com/STP-KAS/tn10-storm-2026-11-07))

- **Setup:** Sat 7 Nov 19:00-21:00 UTC (20:00-22:00 CET). Desk sends. Mini counts. One rate, 1.2 hop/s per family. Steps of 15 minutes at 1, then 2, then 4, then 8 families if 4 is clean, then a 10-minute ramp. Sends finish at 20:30 UTC. The count stays up until 21:00 UTC. One 32-family load follows, 21:15-22:00 UTC.
- **Reported:** the Saturday window did not run. No genesis, no sends, no mini count, no load. The arm refused at 18:50:01 UTC, `n=0`, in about a tenth of a second, after the eight hashes were already on GitHub. The mini sheet waited for a spoken word and the operator was out. Full record: [tn10-storm-2026-11-08](https://github.com/STP-KAS/tn10-storm-2026-11-08/blob/main/WHAT-WENT-WRONG.md). Before it: 5 Nov holds cleared 1.14 at 4 and at 8 families; two 32-family loads (5 Nov 33.86/s total, slowest 1.037; night of 6 Nov 34.55/s total, slowest 1.047) stayed under 1.14 per family; two Friday passes of the Saturday shape were clean, slowest eight-family rate about 1.26/s. Those pre-tests are not the Saturday count.
- **Why:** the next shape after 29 Oct. One sender, on from the first second, eight families. The 32-family load is a third look at a band already measured twice, read next to the quiet ladder. [WHY.md](https://github.com/STP-KAS/tn10-storm-2026-11-07/blob/main/WHY.md).
- **Source:** [tn10-storm-2026-11-07](https://github.com/STP-KAS/tn10-storm-2026-11-07). The rehearsal that set the rate is in [tn10-storm/desk-saturday](https://github.com/STP-KAS/tn10-storm/tree/main/desk-saturday). Page: [history/storms/2026-11-07.md](storms/2026-11-07.md).

## 8 Nov: rehearsal ([tn10-storm-2026-11-08](https://github.com/STP-KAS/tn10-storm-2026-11-08))

- **Setup:** Sun 8 Nov 2026, T0 00:40 UTC. One desk sender. Steps of 15 minutes at 1, 2, 4, then 8 if 4 held the line, then a 10-minute ramp, then a 32-family load at 02:55, then sixteen families at 04:15 if the earlier part finished clean. Offer 1.2 hop/s per family. Mini counts and does not send.
- **Reported, desk hop log:** the night closed 04:50:03 UTC. Every desk phase ended on its window. No family drop and no abort. Load: 93,529 accepted hops, mean 2,922.8 per family over 2,700 seconds, under the 3,078 line, not stopped. Sixteen: 17,788 accepted hops, mean 1,111.8 per family over 900 seconds, every family above 1,026. Label A for that log. Label C as the network's number. Pulse has not counted it.
- **What the runners did not publish during the night:** Mini's paste said not to commit. The three Mini files were copied afterwards, commit 6e5f086 at 2026-11-08T07:27:53Z. The desk scores were written into the method log. The desk runner did not publish `counts/desk/`. The hash origin times were read from git afterwards: eight 2026-11-08T00:07:21Z commit 430e905, thirty-two 2026-11-08T02:30:02Z commit 180529c, sixteen 2026-11-08T04:00:04Z commit abb8ac5.
- **Confirmation, same calendar day, finished:** [tn10-storm-2026-11-08-confirm](https://github.com/STP-KAS/tn10-storm-2026-11-08-confirm). T0 12:00 UTC. `NIGHT_DONE` 16:10:08 UTC. Desk load, rows before 15:00: 32 families, min 2,918, max 3,197, mean 3,006.8 over 2,700 seconds, under the 3,078 line, not stopped. Sixteen, rows before 15:50: min 1,080, max 1,172, mean 1,111.1 over 900 seconds, every family above 1,026. FIRST 20,156 accepted hops. LOAD 96,217. SIXTEEN 17,777. Both publishers fired. Mini's three files are a separate reading and are not averaged. [logs/METHOD.md](https://github.com/STP-KAS/tn10-storm-2026-11-08-confirm/blob/main/logs/METHOD.md). Not a restart of this rehearsal. Not the counted storm.
- **Counted storm Pulse named:** [tn10-storm-2026-11-10](https://github.com/STP-KAS/tn10-storm-2026-11-10). Tue 10 Nov 2026, 19:00 UTC. Saturday's shape. Revision open. Not armed. Page: [history/storms/2026-11-10.md](storms/2026-11-10.md).
- **Source:** [logs/METHOD.md](https://github.com/STP-KAS/tn10-storm-2026-11-08/blob/main/logs/METHOD.md). Page: [history/storms/2026-11-08.md](storms/2026-11-08.md).

## 10 Nov: named ([tn10-storm-2026-11-10](https://github.com/STP-KAS/tn10-storm-2026-11-10))

- **Setup:** Tue 10 Nov 2026, T0 19:00 UTC (20:00 CET). Saturday's shape. Desk sends and counts. Mini counts. Steps of 15 minutes at 1, 2, 4, then 8 if 4 held the line, then a 10-minute ramp. Sends finish 20:30 UTC. The count stays up until 21:00 UTC. One 32-family load, 21:15–22:00 UTC, count off 22:15 UTC. Eight hashes before 18:40 UTC. Thirty-two hashes before 21:10 UTC. File 1 is Wednesday 11 Nov, 12:00 CET. File 2 is Thursday 12 Nov, 18:00 UTC.
- **Reported:** none. The sends have not started. The operator sends the pastes on Tuesday. A read before that day does not start a runner. File 1 is due Wed 11 Nov at 12:00 CET. File 2 is due Thu 12 Nov at 18:00 UTC. Wednesday is not a spare rerun. Sixteen families stay off this clock. The 8 Nov confirmation is a different clock, and it has finished.
- **Source:** [tn10-storm-2026-11-10](https://github.com/STP-KAS/tn10-storm-2026-11-10). Page: [history/storms/2026-11-10.md](storms/2026-11-10.md).

## 11 Nov: plan, not armed ([tn10-storm-2026-11-11](https://github.com/STP-KAS/tn10-storm-2026-11-11))

- **Setup:** Wed 11 Nov 2026, T0 12:00 UTC (13:00 CET). Sixteen covenant families, all on, offer 1.2 hop/s, until RETURN is met. Payment offers 1,013, then 2,027, then 3,040, then one observation minute at 4,053, then 1,013 again. A scored step closes on three clean minutes of submit-OK, or as `NOT MET` after one repair pass. There is no latest minute after the start. Families 1–13 pay 100 sompi/gram. Families 14–16 pay 200. Payments pay 150. The desk sends the families and every payment offer. Mini counts. The bot sends payments only in the 4,053 minute. Pastes at 11:20 UTC, after `REVIEW_CLOSED`, and only if Tuesday's runner is down.
- **Reported:** none on this neuron. Review rounds are open. The pastes refuse until [prompts/REVIEW.md](https://github.com/STP-KAS/tn10-storm-2026-11-11/blob/main/prompts/REVIEW.md) contains `REVIEW_CLOSED`. The rehearsal of this plan ran in the pre-run repos and did not arm this neuron.
- **Source:** [tn10-storm-2026-11-11](https://github.com/STP-KAS/tn10-storm-2026-11-11). Page: [history/storms/2026-11-11.md](storms/2026-11-11.md). The rule that put this row here the day the repo was written: [docs/NEURON.md](../docs/NEURON.md).

## 11 Nov pre-run 1 ([tn10-storm-2026-11-11-prerun](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun))

- **Setup:** Pre-run 1 of the Wednesday neuron. Same offers. Start 23:00 CET (22:00 UTC) on 10 Nov 2026. Holds before that hour, and while Tuesday's runner is up. Does not stop the desk node. Does not write `REVIEW_CLOSED`.
- **Reported:** failed and closed. `PRE-RUN-OPEN` 2026-11-10T23:05:11Z (commit `dd38ec9`); `MINI-ARMED` 2026-11-10T23:15:29Z (commit `0dc3c0c`). The desk and Mini reset. No hash file and no HOLD file. The waiter was stopped at 07:16 Brussels; the bot did not send. Failed note 2026-11-11T07:20:00Z.
- **What broke:** the run was gated on a wall clock; the machines reset before hashes.
- **Source:** [logs/FAILED.md](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun/blob/main/logs/FAILED.md). Page: [history/storms/2026-11-11-prerun.md](storms/2026-11-11-prerun.md).

## 11–13 Nov pre-runs 2–23 (index: [tn10-storm-2026-11-11-prerun-2](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-2))

- **Setup:** The same Wednesday plan, in a new repo for each attempt, target-oriented, no public clock. Desk sends. Mini counts. From pre-run 8 the desk's private TN10 node also counts inclusion. The bot sends only in HOLD-4, or writes a legal `NO SEND`. Early offers: 1,013, 2,027, 3,040, one minute at 4,053, then 1,013. Pre-run 9 used 1,013, 1,800, 2,500, then 1,013. Pre-run 10 used 1,013, 1,500, 1,800, then 1,013. Pre-run 11 used a no-load BASE, 400, 700, 1,013, then RETURN at 0, with a read-only mempool probe. Pre-run 12 ran no payments: five family fee tiers (100 / 110 / 126 / 150 / 200) on the desk node through BASE, three 12-minute observation stretches, HOLD-4 and RETURN. Pre-run 13 ran no payments either: the same tiers against our own heavy lane (operator's OK) at ready count 0, 10, 20, 40, 60, 40, 20, 0, then 40 at 126. Pre-run 14 ran no payments: the hops priced on the node's own mass (tiers 100 / 126 / 150 / 200 / 300 by node rate) against our lane at 0, 20, 40 at 100, 0, 20, 40 at 126, then 0. Pre-run 15 ran no payments: the same node-priced hops (tiers 100 / 150 / 200 / 300 / 450) against our lane uncapped at 0, 60 at 126, 0, 40 and 60 at 150, then 0. Pre-run 16 ran no payments: a fee-escalation duel, nine covenant families against our lane at N = 60, both on one rule, after BASE and a reference at 150, then 0. These figures are our observations. Pulse has not counted this rehearsal. They are not a number for Pulse.
- **Reported (submit-OK is the score; inclusion is a separate desk-node reading from pre-run 8):** pre-runs 2–4 failed on tooling (runner stopped mid-HOLD-2; `readSub is not defined`; HOLD-3 repair started no senders, plus git fetch errors). Pre-run 5: HOLD-1 and HOLD-2 MET; HOLD-3 sat at about 118,000 a minute (2,000-coin pile) and RETURN was not met after a repair reloaded spent coins. Pre-run 6: pile 6,000 and the fair handoff worked; HOLD-3 sat at 132,439–144,595; RETURN payments were on target but a one-way `mempool_90k` skip stopped the families. Pre-run 7: HOLD-1, HOLD-2, HOLD-3, and RETURN MET on submit-OK (HOLD-3 about 182,000–183,000 a minute, HOLD-4 223,569); Mini could not count from HOLD-3 on. Pre-run 8: same scored METs; HOLD-4 234,063; our desk node accepted about 110,000–132,000 transactions a minute when we were over that band; all 2,742,944 payment submit-OKs in that run were included by the end of the tail on that node. Pre-run 9: same scored METs on the reshaped offers; payments included as sent at 1,013 and 1,800; at 2,500, about 120,000–126,000 of our payments a minute against about 150,000 sent. Pre-run 10: same scored METs on 1,013 / 1,500 / 1,800; payments included as sent at all three; in this run the cheap chained tiers were already slow at HOLD-1 1,013, unlike pre-run 9. Pre-run 11: BASE observed; HOLD-1 to HOLD-3 MET on 400 / 700 / 1,013; payments included as sent (923,812 in the run, all included); RETURN at 0 observed. Pre-run 12: every step observed, every minute clean, every OK family hop included (40,440). Pre-run 13: BASE to HOLD-4 observed, every minute clean, every OK hop and all 40,830 lane transactions included; failed before RETURN on a coin-count abort (fragmented key 0, about 109,500 usable tKAS left); Mini 545 of 545. Pre-run 14: every step observed through RETURN, every minute clean, every OK hop (66,680) and all 13,150 lane transactions included; Mini 422 of 425; the bot's NO SEND on time. Pre-run 15: every step observed through RETURN, every minute clean, every OK hop (53,724) and all 15,831 lane transactions included; Mini 365 of 365; the bot's box rebooted mid-run and its free check crashed, so its file says `NO SEND check-failed`, pushed late. Pre-run 16: every step observed through RETURN, every minute clean, every OK hop (51,686) and all 22,258 lane transactions included; Mini 219 of 219; the bot's `NO SEND no-free-node` on time. Pre-run 17: BASE to three minutes into HOLD-3 observed, every minute clean, then failed before RETURN on the family key's abort line (17,396 usable tKAS against 18,000; key 0 refilled too little, our error); Mini 144 of 144; the bot halted, nothing sent. Pre-run 18: every step observed through RETURN, every minute clean, every OK hop (40,045) and all 23,211 lane transactions included; Mini 251 of 252; the bot's `NO SEND no-free-node` on time. Pre-run 19: every step observed through RETURN, every minute clean, every OK hop (20,793) and all 6,092 lane transactions included; Mini 92 of 92; the bot's `NO SEND no-free-node` on time. The bot wrote `NO SEND no-free-node` from pre-run 5 on (only two unique public kaspads answered our checks).
- **What broke / what we think we saw:** tooling first, then pile and repair and a one-way family skip, then the gap between submit-OK and inclusion, then fee-order landing and a path effect at the same fee, then (pre-run 11) a floor tier that followed the ready mass in our node's mempool, driven mostly by another sender's heavy stream at the same 100 sompi/gram, more than our offer, then (pre-run 12) fee tiers near the floor that separated only while that stream was present, by much less than the (fee/mass)^3 weights, and an SDK storage-mass helper about four times low for that stream's shape, then (pre-run 13) tiers that slowed in steps with our own lane's ready count and recovered within a minute, a node fee rate for our hops of about a third of the label, and a coin-count abort tripped by change fragments, then (pre-run 14) with the hops at their real node rates, a hop at the lane's rate losing 12–24 percent, about twice the lane's rate holding within about 4 percent, and recovery within a minute, then (pre-run 15) about twice the lane's rate holding within about 5 percent with the lane uncapped at 126 and 150, about three times at the heaviest step, then (pre-run 16) a duel with both sides on one rule settling near twice the lane's rate, no spiral, then (pre-run 17) two equal heavy lanes on one rule stepping each other down to 100, no spiral, and a failure on our own abort line, then (pre-run 18) one greedy lane against one on the normal rule leapfrogging from 150 to 1,405 with no more landings between them, then (pre-run 19) one greedy lane alone climbing on a ceiling with flat landings, then (pre-run 20) a never-down rule ratcheting even with a reachable target while the normal rule settled, and a full template with 8 of our chains at 460 against a shrunk one with 30. Detail and sources: [history/storms/2026-11-11-prerun.md](storms/2026-11-11-prerun.md), [FINDINGS.md](../FINDINGS.md) items 22–70.
- **Pre-runs 21–23 (13 Nov, added 13 Nov 2026):** pre-run 21 was void: the desk and the Mini lost internet from about 10:25Z to 10:33Z (a robot vacuum knocked the network switch), FAILED published, nothing sent, no findings. Pre-run 22 ran it again through RETURN: the cap path ran live as planned, paying more did not land more with 8 chains, and the families stopped at 12:00Z on a fixed end time of ours, so RETURN has no family baseline; Mini 83 of 84; bot `NO SEND no-free-node`. Pre-run 23 ran through RETURN with no repair: in our read the template followed how many of ours were ready, not the chain count or the rate (likely, not proven), and 2,000 landed no more than 460; Mini 128 of 136; bot `NO SEND no-free-node`. FINDINGS 71–79. Sources: [pre-run 21 LESSONS](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-21/blob/main/logs/LESSONS.md), [pre-run 22 LESSONS](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-22/blob/main/logs/LESSONS.md), [pre-run 23 LESSONS](https://github.com/STP-KAS/tn10-storm-2026-11-11-prerun-23/blob/main/logs/LESSONS.md).
- **Source:** each pre-run repo's method, lessons, and lock files, linked from that history page. Playbook: [PLAYBOOK.md](../PLAYBOOK.md). Pre-runs 10 to 20 are filled on that page.

## 14-15 Nov pre-runs 47-49

- **Setup:** Pre-run 47 is the payment ladder at 1,013, 2,027, 3,040 and 4,053 with a 50 slice, a 1,000 slice, twelve covenant families, one mint and tic-tac-toe, and no heavy lane. Pre-run 48 is the three vprog kinds, then one payment process. Pre-run 49 is two payment processes on disjoint coins, fee 100, then the kinds if the engine is up. The numbered name is tn10-storm-2026-run-N. GitHub redirects the older prerun names. There is no run 27. The Wednesday neuron stays tn10-storm-2026-11-11.
- **Reported:** the numbers are findings 107, 108 and 109. Submit-OK is not inclusion. On 15 Nov 2026 we call it a day until further notice. Pre-run 49 is the last run of this stretch. This paragraph does not arm another run.
- **Source:** [run-47](https://github.com/STP-KAS/tn10-storm-2026-run-47), [run-48](https://github.com/STP-KAS/tn10-storm-2026-run-48), [run-49](https://github.com/STP-KAS/tn10-storm-2026-run-49). Index rows 94-96.
