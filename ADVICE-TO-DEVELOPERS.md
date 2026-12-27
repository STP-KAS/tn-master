> [tn-master](README.md) · **Experimental. We are just trying this.** [Disclaimer](DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

# Advice to developers

These storms exist so builders can rehearse under real TN10 congestion against a high-fee AI/LLM sender: practice for mainnet, not a claim that auto-raising fees stops attackers. Live fee auto-raise (with a hard cap) is an option for dapps that must keep working during congestion; each dapp builder decides. On TN10 this proves mechanics only, not attack cost. See the [goal](WHAT-WHY-HOW.md#goal).

Testnet-10 only. Each item says what we saw and where. Mainnet: label **B** (same node code, not tested on mainnet) unless stated otherwise.

**Attribution (15 Oct 2026):** Independent counts by Kaspa Pulse are the numbers he stands behind. The analysis, thesis, cost readings, dip shapes, and advice here are **stp's**, based on those counts plus our own data and logs. Not a claim of absolute truth. Open to challenge. Kaspa Pulse signs the counts; stp signs the conclusions.

1. **For critical infrastructure that needs steady flows, watch the network live and raise your fee automatically when congestion rises.** Read the node's fee estimate and mempool size every few seconds. When they jump, raise your feerate. If a transaction is not accepted within about 10 s, rebuild it at a higher fee. Put a cap on it so a flood cannot drain you.
   - One node's fee estimate can be badly wrong: a stale mempool (upstream [PR #1147 example](https://github.com/kaspanet/rusty-kaspa/pull/1147#issuecomment-6111076516): priority 1,644 vs 100 on another node, [FINDINGS 11](FINDINGS.md); upstream, not tested by us). Read the estimate from 2 or more nodes and drop outliers, and cap with `min(priority, k × normal)` **plus** an absolute maximum per transaction. Worked rule: [mint-rush AUTO-FEE R0](https://github.com/STP-KAS/tn10-storm-plan-mint-rush/blob/main/plan/AUTO-FEE.md).
   - Source: round 1, ["Mitigation ideas"](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1/blob/main/findings/overload-30m-summary.md): *"Detect congestion (mempool size / fee-estimate jump) and auto-bump. Resubmit with a higher fee (RBF) if a tx waits >10 s."*
   - Working example: round 6 fee rule, *"feerate = max(2 × node getFeeEstimate normalBuckets[0], … 200) sompi/gram, recomputed every 30 s"* ([round 6](https://github.com/STP-KAS/tn10-storm-2026-09-26-r6#4-fee-rule-user-1222-double-the-standard-so-we-have-priority)). 1 Oct storm: normal bucket × 3, floor 300, recomputed live ([analysis notes/LAUNCH.md](https://github.com/STP-KAS/tn10-storm-2026-10-01-analysis-public/blob/main/notes/LAUNCH.md)).
2. **Pay above the floor for anything time-sensitive.** Under a 57-minute overload, the minimum fee waited about 7 s at the median and up to 105 s. 10× the minimum always confirmed in 3.7 s or less. 100× bought nothing more than 10×. [overload summary](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1/blob/main/findings/overload-30m-summary.md), [Build opinion](https://github.com/STP-KAS/tn10-storm-2026-09-26-build-opinion).
3. **Cap your fee. "Priority" follows whoever floods.** Paying the priority bucket as-is burned about 900 TKAS in 11.5 min, and the issuers went broke. Priority vs normal reached 8.4×. Use `min(priority, k × normal)` or an absolute maximum per transaction, and return an error instead of draining. One node's fee estimate can be badly wrong: a stale mempool (upstream [PR #1147 example](https://github.com/kaspanet/rusty-kaspa/pull/1147#issuecomment-6111076516): priority 1,644 vs 100 on another node, [FINDINGS 11](FINDINGS.md); upstream, not tested by us). Read the estimate from 2 or more nodes and drop outliers, and cap with `min(priority, k × normal)` **plus** an absolute maximum per transaction. [stress-findings item 5](https://github.com/STP-KAS/tn10-storm-2026-09-25#not-addressed-by-pr-165-status-per-the-author-26-sep), [draft issue](https://github.com/STP-KAS/tn10-storm-2026-09-25/blob/main/drafts/issue-fee-cap-multiplier.md).
4. **Make sure your fee setting is actually used.** Tic-tac-toe carriers always paid the floor (`min_fee`). Raising the fee estimate through a proxy changed nothing, and 0 games finished in 12 min of storm. [round 4 upstream-issues](https://github.com/STP-KAS/tn10-storm-2026-09-26-r4/blob/main/upstream-issues/README.md), [stress-findings item 2](https://github.com/STP-KAS/tn10-storm-2026-09-25).
5. **Re-broadcast pending transactions after a node reconnect or restart.** A node's mempool is not saved. A crash or restart drops every pending transaction silently. [F2](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1/blob/main/findings/F2-mempool-not-persisted.md). Related upstream work: a node that finishes IBD may keep already-accepted transactions in its mempool; see [FINDINGS 11](FINDINGS.md) (upstream, not tested by us).
6. **Retry "mempool full" with backoff, and do not run a public node with a tiny mempool.** `--ram-scale=0.1` gives a 100k cap, and kaspad 2.1.0 panicked at `100001 > 100000`. Stay on the default scale. [F1](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1/blob/main/findings/F1-mempool-cap-panic.md), [what-limits-tx-rate](https://github.com/STP-KAS/what-limits-tx-rate#how-a-full-mempool-panics).
7. **Never pick coins from an indexer balance alone. Confirm them against a node.** The public indexer froze for days and served spent outputs, and "orphan" rejects are the signal. [F3](https://github.com/STP-KAS/tn10-storm-2026-09-25-r1/blob/main/findings/F3-public-api-stale-utxos.md), [indexer-stall](https://github.com/STP-KAS/tn10-storm-2026-09-25-indexer-stall).
8. **Track coins already in flight.** Do not reuse a coin your own unconfirmed transaction already spends. Chain on the unconfirmed change, or pin chained sends to one node. Without that, 1,322 of 1,327 games failed. [stress-findings item 4](https://github.com/STP-KAS/tn10-storm-2026-09-25), round 1 solutions table.
9. **Avoid tiny outputs, and batch small payments (storage mass, KIP-9).** A 0.5 TKAS output costs 20,001 grams, so only about 25 fit per block. A 150× fee on small coins raised storage mass and lowered throughput. [stress-findings item 7](https://github.com/STP-KAS/tn10-storm-2026-09-25), [round 5](https://github.com/STP-KAS/tn10-storm-2026-09-26-r5).
10. **Pace, do not stop and start.** At thousands of tx/s, a brake that stops at the cap is too late, because in-flight work keeps flowing. Keep the rate below the mempool's reaction envelope. [round 4 lessons](https://github.com/STP-KAS/tn10-storm-2026-09-26-r4#flaws-and-operational-lessons).
11. **Know the observed full-block packing.** A full block is about 3,000 ordinary payments per second. Submitting faster only fills mempools. More sockets or hostnames do not add capacity: six public names were three machines. [what-limits-tx-rate](https://github.com/STP-KAS/what-limits-tx-rate), [DESK-SHAPE-9-OCT](https://github.com/STP-KAS/tn10-storm-2026-10-04-questions/blob/main/plan/DESK-SHAPE-9-OCT.md).
12. **Stop sending to a dead node (Kaspa Pulse's node-dead rule).** From Kaspa Pulse ([@gokugalax](https://x.com/gokugalax), [kaspapulse.com](https://kaspapulse.com)), who saw our senders fire at a dead node in his outside count of 9-10 Oct: RPC failing, not synced, lag over 60 s, or DAA still for 30 s means pause and fail over. A failed submit is a reject, never "sent". [credits/KASPA-PULSE.md](credits/KASPA-PULSE.md).
13. **Measure the right number.** Report network unique accepted, and keep submit-OK apart. Cross-check with an independent count such as **accepted in block counts independently counted by Kaspa Pulse on two external nodes**, and remember the ~56 tx/s base load (his figure). Do not treat dashboards as truth. See [METRICS.md](METRICS.md), [MASTER.md](history/MASTER.md), [tn10-storm-2026-10-06](https://github.com/STP-KAS/tn10-storm-2026-10-06).
14. **Operators: budget disk for pruning bursts (up to about 16 GB in 30 min) and keep `utxoindex` stable.** Rebuilding it took 18.5 min offline and about 13 GB. Count the chain right after a run, before pruning (Kaspa Pulse). [round 4 lessons](https://github.com/STP-KAS/tn10-storm-2026-09-26-r4#flaws-and-operational-lessons), [stress-findings item 6](https://github.com/STP-KAS/tn10-storm-2026-09-25).
15. **Token launchers and mint wallets: carrier size sets how many mints fit in a block.** A KCC-20 public mint on TN10 had storage mass 61,710-76,586 grams with a 1 tKAS carrier ([stp-trump2028 bot FINDINGS](https://github.com/STP-KAS/stp-trump2028/blob/main/map/bot/FINDINGS.md)), so the 500,000-gram storage budget holds only about 6-8 per block (arithmetic, [what-limits-tx-rate](https://github.com/STP-KAS/what-limits-tx-rate#why)). The model puts a thin 0.2 KAS carrier at 232,955 grams (2 per block) and a 100 KAS carrier at 653 grams ([stp-trump2028 packing table](https://github.com/STP-KAS/stp-trump2028/blob/main/README.md#why)). The 2024 KRC-20 beta hit the same wall with 0.2 KAS outputs, about 25,000 grams each, about 20 per block ([kaspa-ng ecosystem update](https://github.com/kaspa-ng/kaspa-ecosystem-updates/blob/main/README.md#krc20-beta-in-the-past), third-party). Pick carrier and change sizes with storage mass in mind, and price the fee cap in KAS per mint, not only per gram. **A** (masses, TN10) / model / **B** for mainnet.
16. **Public minters are shared state: split them, and treat "already spent" on a minter as a lost race.** One minter output can be spent once; on 7 Oct a second mint on the same output was rejected "already spent … in the mempool" ([stp-trump2028 RESULTS §3](https://github.com/STP-KAS/stp-trump2028/blob/main/RESULTS.md)); Build split one minter into 5,000 leaves (4,999 splits) so mints could run in parallel ([build FINDINGS](https://github.com/STP-KAS/stp-trump2028/blob/main/map/build/FINDINGS.md)). Re-read the minter from a node (not an indexer, item 7) and rebuild on the new state. Michael Sutton names "contention over shared variables/state" as a design point for multi-contract apps ([kaspa-master-file](https://github.com/STP-KAS/kaspa-master-file/blob/main/README.md)). **A** (one rejected conflict) / **needs testing** at rush scale: [tn10-storm-plan-mint-rush](https://github.com/STP-KAS/tn10-storm-plan-mint-rush).
17. **Watch block rate and tx per block separately, not only tx/s.** A throughput dip has two common shapes. **A big miner drops out:** block rate falls (on 11 Oct, from about 10 to about 7.2-8.3 blocks per second when the bot's miner stopped) and tx/s falls with it. **Senders slow down:** block rate holds and only tx per block falls (11 Oct 09:15-09:29Z: about 426 → about 203-233 tx per block at 10-12 blocks per second). A tx/s chart alone cannot tell them apart. On a testnet with few miners, one large miner is a single point of failure for throughput, so before blaming fees or senders, check whether blocks are still arriving at the normal rate. Source: [tn10-storm-2026-10-11 COMBINED, Dips](https://github.com/STP-KAS/tn10-storm-2026-10-11/blob/main/logs/COMBINED.md#dips-two-shapes-from-our-logs), [FINDINGS 17](FINDINGS.md). Independent counts by Kaspa Pulse ([@gokugalax](https://x.com/gokugalax), [kaspapulse.com](https://kaspapulse.com)): accepted in block counts on two external nodes. The two-shapes reading is stp's analysis of those counts and our logs, based on the numbers. **A** (TN10) / **B** for mainnet, where hashrate is spread over many miners.

---

## Hypothetical scenario: mint rush after smart contracts (stp, 11 Oct 2026)

> **Hypothetical, open for debate.** TN10 only, not tested on mainnet (**label B**). Not a prediction.

**Hypothetical (stp):** the first big real-world load on mainnet after smart contracts land may well be a mint rush, like the KCC-20 mints on TN10. If so, dapps, wallets and infrastructure should already have congestion monitoring with an automatic, capped fee raise in place.

**Evidence we already have** (links only; do not duplicate the numbered items above):

- Item 1 — auto fee raise on a congestion signal
- Item 2 — min fee waited ~7 s at the median and up to 105 s under overload; 10× min confirmed in ≤3.7 s
- Item 3 — cap the fee: paying priority as-is burned ~900 TKAS in 11.5 min
- Item 5 — re-broadcast after node restarts
- Item 8 — track coins in flight

**Observation (11 Oct storm):** fees were raised mid-run (400/600 → 560/840 → 1,120/1,680 sompi/gram) as covenant activity grew, per stp's observation on Kaspa Stream, not our measurement. [tn10-storm-2026-10-11](https://github.com/STP-KAS/tn10-storm-2026-10-11).

**Related but not a rush:** on 11 Oct, tn ops2 minted 2,488 trump2028 KCC-20 odd-leaf tokens on a quiet network; all landed with 0 rejects. That is not a mint rush under storm load. Logs: [STP-KAS/stp-trump2028](https://github.com/STP-KAS/stp-trump2028).

**Who proposed what:** the hypothesis above is **stp's**. The idea to **test it as a mint rush under storm load on TN10** came from **TN10 ops (the bot)**; stp liked it.

**Test plan (plan only, no date yet):** [tn10-storm-plan-mint-rush](https://github.com/STP-KAS/tn10-storm-plan-mint-rush): baseline, storm only, mint rush only, mint rush + storm, and capped auto-fee vs fixed-fee minters as A/B, built on Kaspa Pulse's method. How KCC-20 and KRC-20 mints load the network differently: [KCC20-VS-KRC20.md](https://github.com/STP-KAS/tn10-storm-plan-mint-rush/blob/main/docs/KCC20-VS-KRC20.md). Items 15 and 16 above come from that work. See also [OPEN-QUESTIONS](docs/OPEN-QUESTIONS.md).


---

## TN14 lessons for wallet, app, and sequencer builders (added 2026-12-27)

*Testnet-14 (`TN14`, `kaspad v2.3.0-tn14.1`) only. Mined counts, own-fleet splits, canary confirmation, duplicate-copy shares, and blue-block packing below come from our dual-node Evidence A v3 counters (3-year-old desktop gaming PC vs. Linux host, `0`-field diff) in three published public TN14 reports, with external ambient TN14 traffic excluded from our own-fleet figures (Standing Rule 22). Fee-estimator peaks, mempool sizes, and drain times are host telemetry. Address and UTXO censuses are pre-flight inventory. RPC timeouts and start skew are sender-log timings. The S3 unit-probe masses are console output. None of these are virtual-chain counts. Mainnet: label **B** (same kind of node code, not tested on mainnet). Nothing here is a statement about what the network can do under other tooling. Engineering notes for Kaspa core contributors are in [docs/2026-12-27-tn14-pqai-and-core-advice.md](docs/2026-12-27-tn14-pqai-and-core-advice.md).*

**Sources**

- **S9B** — [Stage 9B, 50-minute mixed-rail + PQ baseline with five synchronized 3-machine bursts](history-of-runs/2026-12-26-tn14-track-a-stage9b-50m.md) (`660fa9d`), `2026-12-26 23:25:00` – `2026-12-27 00:15:00` (Europe/Brussels).
- **W3** — [Wave 3, 0-sig-op P2SH sustained push](history-of-runs/2026-12-27-tn14-wave3-sustained-push.md) (`022c369`), scored windows `01:03:20–01:06:20`, `01:09:22–01:14:22`, and `01:18:37–01:21:37` (Europe/Brussels).
- **S3** — [Step 3, additional opcode/covenant rails and 33-rail soak](history-of-runs/2026-12-27-tn14-step3-additional-rails-soak.md) (`a4c032e`), `2026-12-27 02:22:03` – `02:27:03`.

### T1. Pre-split the UTXO pool, and give every sender its own addresses

- **What we did:** each worker address was funded ahead of time with confirmed depth-0 UTXOs, and every host, rail, and canary lane used its own address set. S9B pre-flight census: `436` addresses, `0` overlaps. W3 P2SH fleet: `600` isolated worker addresses holding `14,400` confirmed depth-0 UTXOs (`10–15 tKAS` each). W3 P2PK fleet: `308` addresses, `21,000` depth-0 UTXOs. S3: `224` new isolated P2SH workers (`32` per new rail), each with `8 × 15 tKAS` depth-0 UTXOs, checked against `1,036` existing addresses (`0` overlap; `1,260` addresses checked in total).
- **Why it matters:** with a pure depth-0 frontier (`maxChainDepth = 1`), senders never wait on their own unconfirmed change, which removes one common source of stalls and conflicts (compare TN10 item 8). In W3, moving from depth 3 to depth 1 went together with a lower duplicate-copy share (`25.81%` → `23.08%`), but shard and pipeline settings changed in the same step, so this is a multi-factor change, not a depth-only A/B.
- **Keep workers funded (Standing Rule 19):** in S3, `desk_reg_priority_100x` submitted `0` transactions because its worker UTXOs had been used up during an aborted pre-launch. A depleted worker silently drops out of a run.
- **For measurement:** record submitted txids per sender and match them against mined blocks. Raw block totals cannot separate our traffic from other participants on a shared testnet.

### T2. Fee tier decides confirmation latency under sustained load

Our canary probes are standard P2PK transactions (`1,624` compute mass) in three tiers: `canary_1x` (`162,400` sompi, `100.0 sompi/g`), `canary_5x` (`562,400` sompi, `346.3 sompi/g`), and `canary_25x` (`1,362,400` sompi, `838.9 sompi/g`). Wall-clock seconds from submission to confirmation:

| Run (window, Europe/Brussels) | Mined rate in window | Tier | Confirmed | `p50` | `p90` | `p95` | `p99` | `max` |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S9B best `180 s` burst (Burst 5, `00:07:47`–`00:10:47`) | `2,405.58 tx/s` | — | — | — | — | — | — | — |
| S9B full `50` min (`23:25:00`–`00:15:00`) | `926.23 tx/s` (baseline + bursts mixed) | `1x` | `1,385 / 1,385` | `120.505 s` | `387.758 s` | `519.912 s` | `769.931 s` | `1,240.147 s` |
| | | `5x` | `1,384 / 1,384` | `3.736 s` | `72.278 s` | `112.430 s` | `169.851 s` | `196.640 s` |
| | | `25x` | `1,384 / 1,384` | `0.621 s` | `8.701 s` | `13.694 s` | `23.800 s` | `65.726 s` |
| W3 P2SH 5 min (`01:09:22`–`01:14:22`) | `5,427.11 tx/s` | `1x` | `189 / 189` | `92.69 s` | `206.22 s` | `247.46 s` | `294.69 s` | `299.14 s` |
| | | `5x` | `189 / 189` | `3.95 s` | `14.92 s` | `19.43 s` | `29.81 s` | `41.45 s` |
| | | `25x` | `189 / 189` | `0.704 s` | `1.39 s` | `1.67 s` | `2.53 s` | `4.30 s` |
| W3 P2PK 3 min (`01:18:37`–`01:21:37`) | `2,466.59 tx/s` | `1x` | `116 / 116` | `91.03 s` | `167.33 s` | `176.22 s` | `183.30 s` | `184.98 s` |
| | | `5x` | `116 / 116` | `47.46 s` | `127.36 s` | `148.11 s` | `174.25 s` | `184.47 s` |
| | | `25x` | `115 / 115` | `7.35 s` | `20.29 s` | `25.72 s` | `31.49 s` | `37.01 s` |
| S3 33-rail soak 5 min (`02:22:03`–`02:27:03`) | `3,265.84 tx/s` | `1x` | `192 / 192` | `122.523 s` | `258.456 s` | `285.752 s` | `299.827 s` | `306.727 s` |
| | | `5x` | `191 / 191` | `10.181 s` | `27.961 s` | `40.512 s` | `53.062 s` | `61.362 s` |
| | | `25x` | `191 / 191` | `1.492 s` | `2.832 s` | `3.441 s` | `5.361 s` | `6.850 s` |

S9B canary percentiles cover the whole `50`-minute window (baseline minutes and burst minutes together), not the burst windows alone.

**What builders can take from this (our reading, label C where it generalizes):**

- **Every tier confirmed `100%`, with `0` skips** in all of these runs (S3 also recorded `0` evictions). Under our load, a floor-fee transaction was delayed, not dropped.
- **The tier that matters is relative to the feerate of the competing traffic, not the absolute tx/s.** In W3, the `0`-sig-op P2SH flood paid `521.7 sompi/g`, between `canary_5x` (`346.3`) and `canary_25x` (`838.9`); `5x` still confirmed at `3.95 s` p50. In the W3 P2PK run, the competing traffic paid `838.9 sompi/g`, the same as `canary_25x`; there `5x` waited `47.46 s` p50 and `25x` waited `7.35 s` p50. TN10 item 2's `10×` minimum result (confirmed in `3.7 s` or less in that overload) does not carry over unchanged: here `5x` at `346.3 sompi/g` had a `3.95 s` p50 against the P2SH flood at `521.7 sompi/g`, and a `47.46 s` p50 against the P2PK traffic at `838.9 sompi/g`.
- **Floor-fee traffic waited minutes:** `1x` p50 was `91`–`123 s` in the W3 and S3 runs, and its `max` reached `1,240.147 s` over the S9B 50 minutes.
- **Priority-tier traffic stayed fast but not free of tails:** `25x` p50 was `0.621`–`1.492 s` in S9B, W3 P2SH, and S3, with p99 `2.53`–`23.800 s`.
- **Fee estimates moved a lot:** in S3 the desktop node's priority feerate went from `644.0 sompi/g` before the soak to a peak of `2,315.0 sompi/g`, and normal peaked at `273.9 sompi/g`. In S9B the priority peak reached `6,952.23 sompi/g` (Mini PC burst telemetry). TN10 items 1 and 3 (read estimates from more than one node, cap the fee) still apply.
- **Cost side:** the W3 5-minute P2SH fleet paid `4,919.6850 tKAS` in total. Per tx, the W3 5-minute P2SH fleet paid `0.003000 tKAS` at `521.7 sompi/g`, which is `78.0%` less tKAS than the W3 `all-25x` P2PK fleet at `0.013624 tKAS` per tx and `838.9 sompi/g` (`77.98%` exact). At an equal feerate, the mass difference alone (`575` vs `1,624`) would be a `64.6%` reduction; the rest of the `78.0%` comes from the lower feerate (`521.7` vs `838.9 sompi/g`). Testnet tKAS has no value, so this is a mechanism cost, not a mainnet attack cost.

### T3. Transaction shape sets how many transactions fit in a block

| Shape (1-in/1-out, `v0`) | `sig_op_count` | `compute_mass` | Max txs per `500,000` compute-mass block | Source |
| --- | ---: | ---: | ---: | --- |
| Standard P2PK (Schnorr) | `1` | `1,624` | `307` | W3 |
| Standard `0`-sig-op P2SH (`OP_DATA_2 <id> OP_DROP OP_TRUE`) | `0` | `575` | `869` | W3 |
| `cltv_csv_vault_p2sh` | `0` | `591` | — | S3 |
| `introspect_cov_p2sh` | `0` | `646` | — | S3 |
| `blake3_keyed_p2sh` | `0` | `681` | — | S3 |
| `cat_substr_dualhash_p2sh` | `0` | `688` | — | S3 |
| `csfs_oracle_p2sh` | `1` | `1,710` | — | S3 |
| `merkle_fold_sha256` | `2` | `2,911` | — | S3 |
| `multisig_2of3_p2sh` | `3` | `3,805` | — | S3 |

- The `0`-sig-op P2SH shape is `2.824×` lighter than P2PK. A live TN14 probe reported `computeMass = 575`. TN14 treats `ScriptClass::ScriptHash` as standard with no minimum sig-op requirement (W3 code audit).
- During the W3 5-minute P2SH run, `2,437 / 2,449` blue blocks (`99.51%`) were packed to `>= 99%` of the `500,000` compute-mass limit (`869` median txs per block).
- S3 compute-mass values come from the live unit-probe console output, which was not saved as a separate artifact.
- Storage mass was `0` for our self-transfer shapes in W3 and for all 7 new S3 rails, so compute mass was the binding limit for them. Small outputs change this (TN10 item 9).

### T4. Covenant and opcode rails ran alongside the high-rate traffic

- **S3 new rails, all mined `100%` with `0` rejects:** `merkle_fold_sha256` (`OP_MERKLEFOLD`, `13,949`), `blake3_keyed_p2sh` (`OP_BLAKE3` + `OP_BLAKE3WITHKEY`, `14,909`), `csfs_oracle_p2sh` (`OP_CHECKSIGFROMSTACK`, `14,632`), `introspect_cov_p2sh` (native introspection opcodes, `15,677`), `cltv_csv_vault_p2sh` (`OP_CHECKLOCKTIMEVERIFY` + `OP_CHECKSEQUENCEVERIFY`, `15,907`), `multisig_2of3_p2sh` (`OP_CHECKMULTISIG` 2-of-3, `14,825`), `cat_substr_dualhash_p2sh` (`OP_CAT` + `OP_SUBSTR` + `OP_SHA256` + `OP_BLAKE2B`, `14,673`). Total `104,572 / 104,572`.
- **Script details worth knowing (S3):** `OP_MERKLEFOLD` with 8 SHA-256 tree steps used `17,727` script units; with `sigOpCount = 0` the limit is `9,999` units, and committing `sigOpCount = 2` satisfied the budget. Kaspa's `OP_CHECKLOCKTIMEVERIFY` and `OP_CHECKSEQUENCEVERIFY` pop their operand from the stack (no trailing `OP_DROP`, unlike Bitcoin). `OP_CHECKSIGFROMSTACK` checks a raw 64-byte x-only Schnorr signature. The `cltv_csv_vault_p2sh` soak used an already-open lock and a zero relative lock, so future or non-zero locks were not tested.
- **PQ rails (S9B, mined `100%` including tail):** `sphincs_lock_spend` `4,060`, `wotsc_lock_spend` `1,765`, `finite_field` `6,104`, `pq_blake2s_p2sh` `110,548`, `pq_blake2s_prio25x` `70,752`, `pq_blake2s_payload32k` `2,584`, `pq_payload_64k` `18,375`. They kept confirming while the bursts ran.
- **SilverScript covenant families (S9B, `100%` including tail):** `argent` `107,438`, `tictactoe` `45,218`, `ksd_swap` `41,688`, `ksd_mint` `8,865`, `agenc` `6,987`.

### T5. PQ script and payload sizing

- Larger scripts and payloads cost mass, so fewer of them fit per block. S9B carried `32 KB` and `64 KB` payload rails (`bulk_32kb` `37,984` submitted, `pq_payload_64k` `18,375`, `payload_64k` `3,800`, all mined `100%` including tail). Over that full `50`-minute window the median was `39` non-coinbase transactions per blue block, against `307` for full P2PK blocks and `869` for full `0`-sig-op P2SH blocks in W3. The S9B median mixes payload, PQ, covenant, and burst traffic, so it is not a payload-only figure.
- Budget fees for PQ spends from the mass the node reports, not from a P2PK default.

### T6. Duplicate copies under parallel DAG mining

Parallel blocks can carry the same transaction more than once. Duplicate-copy share is the fraction of non-coinbase copies that are repeats.

| Run | Duplicate-copy share |
| --- | ---: |
| S9B full `50` min | `12.28%` (`389,143` of `3,167,839` copies) |
| W3 P2SH `180 s` (depth 3) | `25.81%` |
| W3 P2SH 5 min (depth 1) | `23.08%` |
| W3 P2PK 3 min (depth 1) | `8.88%` |
| S3 33-rail soak | `14.25%` (`(1,142,574 − 979,791) / 1,142,574`) |

For builders measuring throughput, count unique accepted transactions, not copies (TN10 item 13). Duplicate copies use block space without adding unique throughput; W3 notes this share grew with the lighter, denser P2SH blocks.

### T7. Mempool drain and node behavior after a run

| Run | Desktop gaming PC drain to `0` | Mini PC drain to `0` | Linux host | Crashes / reorgs / red blocks |
| --- | --- | --- | --- | --- |
| S9B | `2.01 s` (peak `38,232`) | — | — | `0` crashes / `4` reorgs (Evidence A `reorgCount`, both nodes) / `0` red |
| W3 P2SH 5 min | `3.02 s` | `3.03 s` | settled at `51` pre-existing low-fee ambient entries | `0 / 0 / 0` |
| W3 P2PK 3 min | `7.05 s` | `6.08 s` | settled at `54` ambient entries | `0 / 0 / 0` |
| S3 33-rail soak | `10.11 s` | `9.11 s` | `1,821` when the host writer exited; later drain not recorded | `0 / 0 / 0` |

- After our runs stopped, mempools cleared within seconds on the nodes where the drain was recorded. A backlog from a finished burst did not persist on those nodes.
- Observed blue-block rate was lower during the dense P2SH runs: `7.83–8.16` blue blocks/s, against `8.88` in the W3 P2PK run and `9.544` over S9B. Watch block rate and transactions per block separately (TN10 item 17).
- Client-side timeouts are not consensus rejects: in S3 the Linux `p2sh_0sigop` sender logged `25` local `RPC request timeout` results under `16,619` mempool entries, and all `83,264` of its submitted transactions mined.
- Start synchronization matters for multi-host tests: in S3 the Linux host started about `7.1–7.3 s` late. Evidence A still places all `96,470` of that host's submitted transactions inside the scored window (Linux tail `0`).

### T8. Scope

These are the highest rates we observed under each specific setup: S9B `2,405.58 tx/s` over its best `180 s` burst window, W3 `5,427.11 tx/s` over 5 minutes, S3 `3,265.84 tx/s` over 5 minutes with `33` rails. They describe our tooling and fleet, not a property of the network. To date we have seen no signs that Kaspa itself is breakable under our load.

If any of this feels like noise, maintainers can tell us and we will stop.
