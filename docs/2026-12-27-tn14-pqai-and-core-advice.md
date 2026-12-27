> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only (`TN10`, `TN13`, `TN14`, closed environments); tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

# TN14 PQAI and testnet-to-mainnet engineering notes for Kaspa core contributors

- **Written:** 2026-12-27 (Europe/Brussels, CET / UTC+1)
- **Network of the evidence:** Kaspa Testnet-14 (`TN14`) only, `kaspad v2.3.0-tn14.1`. Strictly testnet; nothing here was run on mainnet.
- **Campaign step:** Step 4 of [docs/TN14-CAMPAIGN-PLAN.md](TN14-CAMPAIGN-PLAN.md) (post-Stage-9 public write-ups).
- **Companion page for builders:** [ADVICE-TO-DEVELOPERS.md](../ADVICE-TO-DEVELOPERS.md) (section "TN14 lessons for wallet, app, and sequencer builders").
- **Status:** experimental notes from one small team, modestly offered. Not a vulnerability report, not a claim about mainnet behavior, and not a proposal.

## Evidence used

Mined counts, per-sender txid attribution, canary confirmation, duplicate-copy shares, and block packing are dual-node Evidence A v3 counts (`getVirtualChainFromBlock`), computed independently on the 3-year-old desktop gaming PC and the Linux host with a `0`-field diff, with external ambient TN14 traffic excluded from our own-fleet figures (Standing Rules 12 and 22). Fee-estimator samples, mempool and disk telemetry, and the S3 unit-probe masses are separate measurements taken from host telemetry or console output. Each report was adversarially cross-audited by local Grok Build before publication.

| Short name | Report | Window (Europe/Brussels) | Profile |
| --- | --- | --- | --- |
| **S9B** | [Stage 9B 50-minute mixed-rail + PQ baseline](../history-of-runs/2026-12-26-tn14-track-a-stage9b-50m.md) (`660fa9d`) | `2026-12-26 23:25:00` – `2026-12-27 00:15:00` | 26-rail mix + PQ, five synchronized `180 s` 3-machine `all-25x` bursts |
| **W3** | [Wave 3 sustained push](../history-of-runs/2026-12-27-tn14-wave3-sustained-push.md) (`022c369`) | `01:03:20–01:06:20`, `01:09:22–01:14:22`, `01:18:37–01:21:37` | `0`-sig-op P2SH 5-minute run, plus a P2PK comparison run |
| **S3** | [Step 3 additional rails soak](../history-of-runs/2026-12-27-tn14-step3-additional-rails-soak.md) (`a4c032e`) | `2026-12-27 02:22:03` – `02:27:03` | `33` active rails: `0`-sig-op P2SH, 7 new opcode/covenant rails, PQ, SilverScript covenant families, payloads, canaries |

Hardware: a 3-year-old desktop gaming PC, a Mini PC, and a Linux host, all consumer or small cloud machines, coordinated by AI assistants (Grok Bot and local Grok Build).

## 1. Why we are writing this

The framing below follows the "Why We Are Testing This" section of [docs/TN14-CAMPAIGN-PLAN.md](TN14-CAMPAIGN-PLAN.md).

1. **Testnet-to-mainnet mechanism validity.** If a congestion or sequencer-liveness pattern can be executed on testnet with protocol-valid transactions, by one operator, with modest consumer compute and AI coordination, then the same mechanism is likely possible on mainnet. The big difference is economic: tKAS has no value, while mainnet fees cost real KAS. Cost raises the practical bar on mainnet, but cost alone does not make the mechanism impossible.
2. **Critical-infrastructure sequencing standard.** If Kaspa is hypothetically evaluated as a sequencer for critical infrastructure that needs stable, predictable sequencing, anyone evaluating it needs to know honestly whether the network can be briefly congested or disrupted, with mempools filled and legitimate transactions delayed.
3. **The possibility itself is the point.** Motives can be debated, but if it is possible to briefly interrupt or congest the network using purely protocol-valid transactions, that possibility itself matters for anyone evaluating Kaspa as a critical-infrastructure sequencer. We note plainly that, to date, we have seen no signs that Kaspa itself is breakable under our load.
4. **More than one possible motivation.** A flood could be non-financial (vandalism, competitive disruption, reputational pressure). There is also a hypothetical economic angle: once Kaspa secured high-value infrastructure, deliberately congesting it so infrastructure traffic stalls in mempools could be paired with a short position on KAS or exposed markets, where a successful disruption might offset or exceed the fee cost, despite the execution risk. This is a hypothesis we have not tested.
5. **An open engineering debate.** Whether protection belongs in consensus or protocol rules inside Kaspa core, or remains the responsibility of operators and applications using Kaspa as a sequencing layer, is a genuine open question. Our upcoming Phase B "Solutions at Scale" study ([campaign plan](TN14-CAMPAIGN-PLAN.md#follow-up-study-solutions-at-scale)) plans to build, simulate, and compare concrete options on both tracks, so we can bring tested engineering options rather than only problem statements.

## 2. What the runs showed

### 2.1 Throughput observed (unique accepted non-coinbase transactions)

| Run | Window length | Mined in window | Mined `tx/s` | Own-fleet `tx/s` | External excluded | Peak minute | Peak 10 s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S9B full window | `3,000 s` | `2,778,696` | `926.23` | `921.63` | `13,796` | `2,557.98` | `2,930.00` |
| S9B best `180 s` burst (Burst 5) | `180 s` | `433,005` | `2,405.58` | `2,402.48` | `558` | — | — |
| W3 P2SH `180 s` | `180 s` | `897,428` | `4,985.71` | `4,982.18` | `636` | `5,206.52` | `5,615.90` |
| W3 P2SH 5 min | `300 s` | `1,628,133` | `5,427.11` | `5,423.62` | `1,048` | `5,713.18` | `6,132.00` |
| W3 P2PK 3 min | `180 s` | `443,986` | `2,466.59` | `2,463.61` | `537` | `2,484.75` | `3,037.40` |
| S3 33-rail soak | `300 s` | `979,752` | `3,265.84` | `3,262.17` | `1,100` | `3,385.00` | `3,921.60` |

These are the highest rates we observed under each specific setup and tooling. They are not a statement about what the network can do under other tooling. In W3 and S3 every own-fleet submitted transaction was mined (`0` unmined); in S9B every own-fleet submitted txid was mined within the window plus the `60 s` tail.

### 2.2 Fees

| Run | Load-traffic fee | Node feerate observations |
| --- | --- | --- |
| S9B | Burst workers `29,681.804984 tKAS`; canaries `28.888472 tKAS` (baseline rail fees not recorded) | Priority peak `6,952.23 sompi/g` (Mini PC), normal peak `817.22 sompi/g` |
| W3 P2SH 5 min | `4,919.6850 tKAS`, `0.003000 tKAS` per tx, `521.7 sompi/g` | — |
| W3 P2PK 3 min | `6,307.8166 tKAS`, `0.013624 tKAS` per tx, `838.9 sompi/g` | — |
| S3 | `p2sh_0sigop` + 7 new rails `3,413.4031 tKAS` (`~515–542 sompi/g`); canaries `3.9882 tKAS`; tracked total `3,417.3913 tKAS` | Priority `644.0` before the soak, peak `2,315.0 sompi/g`; normal peak `273.9 sompi/g` |

Per transaction, the W3 5-minute P2SH fleet paid `0.003000 tKAS` at `521.7 sompi/g`, `78.0%` less tKAS than the W3 `all-25x` P2PK fleet at `0.013624 tKAS` and `838.9 sompi/g` (`77.98%` exact). At an equal feerate, the mass difference alone (`575` vs `1,624`) would be a `64.6%` reduction; the rest of the `78.0%` comes from the lower feerate (`521.7` vs `838.9 sompi/g`). Because tKAS has no value, these are mechanism costs on testnet, not mainnet attack costs. We have not yet measured a defender-versus-load cost ratio under a controlled defender policy; that is part of the planned Phase B work.

### 2.3 Confirmation latency by fee tier

Canary probes are standard P2PK transactions in three tiers: `1x` (`100.0 sompi/g`), `5x` (`346.3 sompi/g`), `25x` (`838.9 sompi/g`). Wall-clock seconds.

| Run | Tier | Confirmed | `p50` | `p90` | `p95` | `p99` | `max` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S9B (full `50` min) | `1x` | `1,385 / 1,385` | `120.505` | `387.758` | `519.912` | `769.931` | `1,240.147` |
| | `5x` | `1,384 / 1,384` | `3.736` | `72.278` | `112.430` | `169.851` | `196.640` |
| | `25x` | `1,384 / 1,384` | `0.621` | `8.701` | `13.694` | `23.800` | `65.726` |
| W3 P2SH 5 min (`5,427.11 tx/s`) | `1x` | `189 / 189` | `92.69` | `206.22` | `247.46` | `294.69` | `299.14` |
| | `5x` | `189 / 189` | `3.95` | `14.92` | `19.43` | `29.81` | `41.45` |
| | `25x` | `189 / 189` | `0.704` | `1.39` | `1.67` | `2.53` | `4.30` |
| W3 P2PK 3 min (`2,466.59 tx/s`) | `1x` | `116 / 116` | `91.03` | `167.33` | `176.22` | `183.30` | `184.98` |
| | `5x` | `116 / 116` | `47.46` | `127.36` | `148.11` | `174.25` | `184.47` |
| | `25x` | `115 / 115` | `7.35` | `20.29` | `25.72` | `31.49` | `37.01` |
| S3 33-rail soak (`3,265.84 tx/s`) | `1x` | `192 / 192` | `122.523` | `258.456` | `285.752` | `299.827` | `306.727` |
| | `5x` | `191 / 191` | `10.181` | `27.961` | `40.512` | `53.062` | `61.362` |
| | `25x` | `191 / 191` | `1.492` | `2.832` | `3.441` | `5.361` | `6.850` |

- Every canary confirmed (`100%`, `0` skips; S3 also `0` evictions). Under our load, low-fee traffic was delayed rather than dropped.
- `25x` stayed near or under `1.5 s` p50 in S9B, W3 P2SH, and S3, but its tail reached `65.726 s` max over the S9B 50 minutes.
- `5x` latency depended on the feerate of the competing traffic: `3.95 s` p50 against the W3 P2SH flood at `521.7 sompi/g`, but `47.46 s` p50 against the W3 P2PK traffic at `838.9 sompi/g`.
- `1x` waited `91`–`123 s` at the median in W3 and S3.
- S3 reported an `82×` p50 separation between `25x` and `1x` (`122.523 / 1.492`).

This is relevant to the phased-protection question in the campaign plan: whether high-value sequencing can be shielded by fee tier during sustained load while lower-priority traffic waits. Our data so far shows fee tier strongly separates latency, but it does not yet test a defender policy, and the `25x` tier is not immune to tails.

### 2.4 Transaction mass, PQ rails, and opcode rails

- **Mass:** standard P2PK `1,624` compute mass (`307` per `500,000` block); standard `0`-sig-op P2SH `575` (`869` per block), `2.824×` lighter (W3, live probe node-reported `computeMass = 575`).
- **Block packing:** in the W3 5-minute P2SH run, `2,437 / 2,449` blue blocks (`99.51%`) were packed to `>= 99%` of the compute-mass limit.
- **New S3 rails (compute mass):** `cltv_csv_vault_p2sh` `591`, `introspect_cov_p2sh` `646`, `blake3_keyed_p2sh` `681`, `cat_substr_dualhash_p2sh` `688`, `csfs_oracle_p2sh` `1,710`, `merkle_fold_sha256` `2,911`, `multisig_2of3_p2sh` `3,805`. All `104,572 / 104,572` mined, `0` rejects. These mass values come from the live unit-probe console output, which was not saved as a separate artifact.
- **Script units:** `OP_MERKLEFOLD` with 8 SHA-256 tree steps used `17,727` script units; `sigOpCount = 0` enforces a `9,999`-unit limit, and committing `sigOpCount = 2` satisfied the budget (S3).
- **PQ rails in S9B, mined `100%` including tail:** `sphincs_lock_spend` `4,060`, `wotsc_lock_spend` `1,765`, `finite_field` `6,104`, `pq_blake2s_p2sh` `110,548`, `pq_blake2s_prio25x` `70,752`, `pq_blake2s_payload32k` `2,584`, `pq_payload_64k` `18,375`. Payload rails `bulk_32kb` `37,984` and `payload_64k` `3,800` also mined `100%`.
- **SilverScript covenant families in S9B, `100%` including tail:** `argent` `107,438`, `tictactoe` `45,218`, `ksd_swap` `41,688`, `ksd_mint` `8,865`, `agenc` `6,987`.
- **Mixed packing:** over the S9B `50` minutes the median was `39` non-coinbase transactions per blue block and median compute use `57.12%`, with `6,313 / 28,632` blue blocks `>= 99%` compute-mass full. The S9B mix included large payloads, PQ scripts, and covenant traffic.

### 2.5 Duplicate copies under parallel DAG mining

| Run | Duplicate-copy share |
| --- | ---: |
| S9B full `50` min | `12.28%` (`389,143` of `3,167,839` copies) |
| W3 P2SH `180 s` | `25.81%` |
| W3 P2SH 5 min | `23.08%` |
| W3 P2PK 3 min | `8.88%` |
| S3 33-rail soak | `14.25%` |

Duplicate copies occupy block space without adding unique throughput. In W3 the share was higher with the lighter, denser P2SH transactions than with P2PK. The campaign plan lists cross-block template diversity as one protocol-side question for Phase B; we have not tested any change here.

### 2.6 Node stability

| Check | S9B | W3 (three scored runs) | S3 |
| --- | --- | --- | --- |
| `kaspad` crashes | `0` | `0` | `0` |
| Reorgs | `4` (Evidence A `reorgCount`, both nodes) | `0` | `0` |
| Red blocks | `0` | `0` | `0` |
| Mempool drain after run | desktop `0` in `2.01 s` (peak `38,232`) | desktop `3.02 s` / `7.05 s`, Mini `3.03 s` / `6.08 s`; Linux settled at `51` / `54` pre-existing ambient entries | desktop `0` in `10.11 s`, Mini `0` in `9.11 s`; Linux `1,821` when its writer exited, later drain not recorded |
| Minimum free disk | `>= 72.69 GB` | `>= 69.80 GB` | `>= 67.90 GB` |

Observed blue-block rate was `7.83–8.16` blue blocks/s during the W3 P2SH runs, against `8.88` in the W3 P2PK run and `9.544` over S9B, with `0` red blocks.

To date we have seen no signs that Kaspa itself is breakable under our load. Nodes stayed up, and on the nodes where the drain was recorded, mempools returned to `0` within seconds after our senders stopped.

## 3. Questions we would respectfully put forward

These are questions, not recommendations:

1. Is brief, protocol-valid congestion that delays low-fee traffic by minutes, as measured above on TN14, acceptable for uses that need predictable sequencing, or is it something operators are expected to handle themselves with fee policy?
2. Should fee-tier priority be treated as the intended protection for time-sensitive traffic? Our canaries show it helps a lot, but its latency depends on the feerate of competing traffic, and tails exist.
3. Is the duplicate-copy share under dense parallel-block mining worth studying for block-template construction?
4. Does PQ and large-payload traffic change the mass accounting tradeoffs in ways worth measuring separately?

Our Phase B study plans to look at both operator-side and protocol-side options and to report measured tradeoffs.

## 4. Scope and limits

- Testnet only. Mainnet transfer is a mechanism argument (label **B**), not a measurement.
- S9B recorded `4` reorgs by Evidence A `reorgCount`; we report it as measured.
- Some telemetry is incomplete: S9B baseline rail fees were not recorded, and the Linux host's post-soak drain in S3 was not recorded.
- S3 `cltv_csv_vault_p2sh` used an already-open lock and a zero relative lock.
- Operational misses are logged in the source reports (failed or aborted launches, start skew).

If any of this feels like noise, maintainers can tell us and we will stop.
