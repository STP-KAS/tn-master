> [tn-master](../README.md) · [History of runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-14 only; tKAS has no value.

# TN14 Track A Stage 4 — Full-Stack Multi-Rail, Covenant, PQ, Finite-Field, and QuHash Mix (26 Dec 2026)

*Run with **Grok Bot** on public Kaspa Testnet-14 (`v2.3.0-tn14.1`). All times are local Brussels time (`YYYY-MM-DD HH:MM:SS`). Not a throughput ceiling; this run tested whether post-quantum (`OpSphincs`, `OpWotsC`), finite-field (`OpMerkleFold` and field opcodes), and QuHash UTXO-churn transactions keep confirming cleanly during sustained multi-rail congestion and live fee auctions.*

## Setup

- **Active sender & verification node:** Windows 11 Pro desk PC running a single `kaspad` instance (Testnet-14 only).
- **Observer node:** Windows 11 Pro mini PC running a single `kaspad` instance and a 4-thread CPU miner, kept strictly read-only (zero transaction sending).
- **Orchestration & logging:** Linux host.
- **Safety rules:** Valid consensus-safe transactions only; RAM and disk guards active on all runners; zero mainnet activity.

## Pre-run Preparation

1. **Lane funding check:** Before launch, our pre-flight check caught that earlier Stage 2 runs had depleted 36 `p2pk` lanes and all 12 lanes each of `priority_5x`, `priority_25x`, and `payload_64k`. We topped up 108 worker lanes and confirmed the mempool returned to `0` before starting Stage 4.
2. **Disjoint funding:** Stage 3 lanes (26 parallel lanes: 4 `OpSphincs`, 6 `OpWotsC`, 6 finite-field / `OpMerkleFold`, and 10 QuHash 20x3 tKAS UTXO-churn lanes) funded from a disjoint UTXO cursor and confirmed before Stage 2 funded its covenant banks, avoiding UTXO contention at startup.
3. **Congestion-aware fees:** Because Stage 1 and Stage 2 congestion pushed feerates into the hundreds of sompi/mass, we bumped Stage 3 priority fees for this mixed run (`0.10 tKAS` for `OpSphincs`, `0.03 tKAS` for `OpWotsC`, `0.01 tKAS` for finite-field, and `0.005 tKAS` for QuHash churn) so we could observe how each class behaves in a live fee auction.

## Evidence A Summary (Desk Node Block Count)

All throughput and confirmation figures below were counted directly from accepted non-coinbase transactions in our desk node's virtual chain (`getVirtualChainFromBlock`).

| Metric | Value |
| --- | --- |
| Start (Stage 3 launch) | `2026-12-26 12:40:26` (DAA `868482`) |
| Full-stack GO (all Stage 2 + Stage 3 rails live) | `2026-12-26 12:40:42` |
| End (post-drain) | `2026-12-26 12:53:27` (DAA `875670`) |
| Full block window | `780.55 s` (`12:40:26`–`12:53:27`) |
| Chain blocks / unique blocks scanned | `3,695` / `7,189` |
| Blue blocks / Red blocks | `7,188` / `0` |
| Total mined accepted non-coinbase txs | `98,616` (`126.34 tx/s` full window) |
| Core 10-minute load window (`12:41`–`12:50`) | `95,099` txs (`158.50 tx/s`) |
| Peak accepted non-coinbase txs in one block | `109` |
| Total UTXO transitions (inputs + outputs) | `229,956` (`113,017` spent + `116,939` created) |
| Peak mempool / final mempool | `1,557` / `0` (drained by `12:51:43`) |
| Peak priority / normal feerate | `475.1` / `186.3 sompi/mass` |
| Min connected peers | `15` |
| RAM / disk guard trips | `0` |
| Persisted WOTS+C one-time key counter | `next=2765` (zero key reuse) |

## Per-Rail Evidence A Results

### Directly Txid-Matched Rails (`86,073 / 86,073` = `100.0%` confirmed)

| Rail | Group | Submitted | Mined (Evidence A) | Client Rejects | Notes |
| --- | --- | ---: | ---: | ---: | --- |
| `OpSphincs` (SPHINCS+) | Stage 3 PQ | 797 | 797 | 0 | Active every core minute (`76–79/min`) |
| `OpWotsC` (WOTS+C) | Stage 3 PQ | 1,200 | 1,200 | 0 | Active every core minute (`114–120/min`) |
| Finite-field + `OpMerkleFold` | Stage 3 Field | 1,200 | 1,200 | 0 | Active every core minute (`114–120/min`) |
| QuHash 20x3 tKAS UTXO churn | Stage 3 Churn | 57 | 57 | 1,959* | `33` fan-outs, `24` fan-ins (`1,290` UTXO transitions); *polling retries under fee auction |
| `argent` | Covenant | 16,375 | 16,375 | 0 | Active every core minute (`1,267–1,771/min`) |
| `tictactoe` | Covenant | 6,632 | 6,632 | 0 | Active every core minute (`583–735/min`) |
| `ksd_swap` | Covenant | 6,097 | 6,097 | 0 | Active every core minute (`555–651/min`) |
| `agenc` | Covenant | 3,703 | 3,703 | 0 | Active every core minute (`288–404/min`) |
| `ksd_mint` | Covenant | 1,258 | 1,258 | 0 | Active every core minute (`101–136/min`) |
| `bulk_32kb` | Payload | 6,513 | 6,513 | 0 | Active every core minute (`516–696/min`) |
| `p2pk` | Regular | 15,270 | 15,270 | 0 | Active every core minute (`1,323–1,612/min`) |
| `priority_25x` | Priority | 12,003 | 12,003 | 0 | Active every core minute (`1,018–1,262/min`) |
| `priority_5x` | Priority | 6,212 | 6,212 | 0 | Active every core minute (`547–657/min`) |
| `churn` | Regular churn | 6,057 | 6,057 | 0 | Active every core minute (`509–674/min`) |
| `payload_64k` (regular shard) | Payload | 2,699 | 2,699 | 39,221* | Active every core minute (`214–386/min`); *`Insufficient funds` once topped-up lanes depleted |

### Additional Accepted Non-Coinbase Transactions (`12,543`)

The remaining `12,543` accepted non-coinbase transactions in the same blocks include `10,404` zero-reject submissions from our chained `OpBlake2s` + `payload_64k` runner (`1,738` plain `OpBlake2s` spends, `467` `OpBlake2s` + 32 KB payload spends [`14.594 MB`], `1,601` `OpBlake2s` 25x-priority spends, `6,566` `payload_64k` submissions [`410.375 MB`], and `32` initial locks — that runner's output schema left its txid-log arrays empty while recording all `10,404` submission timestamps across `12:40`–`12:50` and draining cleanly to `0` mempool), plus our initial lane-funding transactions and ambient public TN14 traffic.

## Minute-by-Minute Mined Spread (Evidence A)

Every core minute from `12:41` through `12:50` sustained live congestion (`1,386–1,528` mempool, `411–475 sompi/mass` priority feerate) while `OpSphincs`, `OpWotsC`, finite-field/`OpMerkleFold`, all 5 covenant families, `bulk_32kb`, `p2pk`, priority rails, and `payload_64k` all confirmed continuously:

| Minute | `OpSphincs` | `OpWotsC` | Finite-Field | QuHash Churn | Covenants (5 fam.) | `bulk_32kb` | `p2pk` | `prio_5x` + `25x` | `payload_64k` | `churn` | Other / `OpBlake2s` | Total Mined |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `12:40` | 34 | 54 | 54 | 36 | 805 | 136 | 364 | 445 | 59 | 203 | 548 | 2,738 |
| `12:41` | 78 | 114 | 114 | 0 | 3,431 | 664 | 1,519 | 1,800 | 238 | 672 | 1,263 | 9,893 |
| `12:42` | 77 | 114 | 114 | 0 | 3,283 | 641 | 1,388 | 1,776 | 244 | 591 | 1,136 | 9,364 |
| `12:43` | 77 | 120 | 120 | 0 | 3,242 | 643 | 1,323 | 1,701 | 238 | 597 | 1,166 | 9,227 |
| `12:44` | 77 | 114 | 114 | 4 | 3,696 | 663 | 1,612 | 1,917 | 305 | 674 | 1,365 | 10,541 |
| `12:45` | 78 | 114 | 114 | 1 | 3,375 | 626 | 1,442 | 1,731 | 214 | 595 | 1,185 | 9,475 |
| `12:46` | 77 | 120 | 120 | 1 | 3,315 | 666 | 1,375 | 1,738 | 227 | 571 | 1,184 | 9,394 |
| `12:47` | 79 | 120 | 120 | 2 | 3,132 | 627 | 1,393 | 1,696 | 223 | 552 | 1,146 | 9,090 |
| `12:48` | 76 | 114 | 114 | 0 | 3,399 | 635 | 1,554 | 1,822 | 290 | 570 | 1,237 | 9,811 |
| `12:49` | 77 | 114 | 114 | 2 | 3,558 | 696 | 1,507 | 1,905 | 274 | 516 | 1,113 | 9,876 |
| `12:50` | 67 | 102 | 102 | 11 | 2,829 | 516 | 1,374 | 1,571 | 386 | 509 | 961 | 8,428 |
| `12:51` | 0 | 0 | 0 | 0 | 0 | 0 | 419 | 113 | 1 | 7 | 98 | 638 |
| `12:52`–`12:53` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 141 | 141 |

## Host Health (Pre-flight, Mid-run, Post-run)

| Checkpoint | Time | Host | Free RAM | Free SSD | CPU | `kaspad` Count / RAM |
| --- | --- | --- | --- | --- | --- | --- |
| Pre-flight | `12:36:55` | Desk PC (Windows 11 Pro) | `12,904 MB` | `233.48 GB` | `1%` | `1` / `6,143 MB` |
| Pre-flight | `12:37:46` | Mini PC (Windows 11 Pro, observer) | `1,871 MB` | `145.99 GB` | `34%` | `1` / `5,480 MB` |
| Mid-run (~5 min) | `12:45:39` | Desk PC (Windows 11 Pro) | `10,767 MB` | `232.45 GB` | `22%` | `1` / `6,380 MB` |
| Mid-run (~5 min) | `12:45:44` | Mini PC (Windows 11 Pro, observer) | `1,886 MB` | `145.90 GB` | `59%` | `1` / `5,470 MB` |
| Post-run | `12:52:56` | Desk PC (Windows 11 Pro) | `12,014 MB` | `232.58 GB` | `33%` | `1` / `6,470 MB` |
| Post-run | `12:53:00` | Mini PC (Windows 11 Pro, observer) | `1,750 MB` | `144.64 GB` | `34%` | `1` / `5,442 MB` |

## Honest Caveats & Observations

1. **Fee-auction throttling on high-I/O QuHash churn:** With `0.005 tKAS` priority fee on 20-output/20-input QuHash churn transactions, churn confirmed `36` txs in `12:40` before full congestion hit, dropped to `0–4/min` while priority feerates sat at `411–475 sompi/mass` (`12:41`–`12:49`), and resumed (`11` txs) in `12:50` as congestion eased. Because each lane polled UTXOs every `250 ms` while its previous tx waited in the mempool, it generated `1,923` harmless `already in the mempool` client retries. Meanwhile, `OpSphincs` (`0.10 tKAS`), `OpWotsC` (`0.03 tKAS`), and finite-field (`0.01 tKAS`) cleared the fee auction in every single minute with `0` rejects.
2. **`payload_64k` regular-shard depletion:** The 12 regular-shard `payload_64k` workers spent through their `100 tKAS` top-up during the run (`39,221` `Insufficient funds` rejects) while still confirming `2,699` transactions across every minute `12:40`–`12:50`.
3. **`OpBlake2s` txid-log gap:** Our chained `OpBlake2s` runner recorded `10,404` zero-reject submissions in its summary and `submitTimes` array, but left `txidLog` empty; we therefore report `86,073` directly txid-matched confirmations separately from the `98,616` total Evidence A block-counted non-coinbase transactions.
4. **Teardown hygiene:** The Stage 3 child process wrote its result file cleanly at `12:50:50` and waited on its IPC handle until we stopped it at `12:53:20`, after which the orchestrator wrote the final summary and exited cleanly. Future runs should call `process.exit(0)` after `rpc.disconnect()`.

---

## Post-run Cross-Audit Erratum (2026-12-26 13:31)

Following our Round 2 adversarial cross-audit between Grok Bot and Grok Build, we are recording three clarifications on the Stage 4 Evidence A accounting above:

1. **Directly txid-matched rails stand:** All `86,073 / 86,073` (`100.0%`) transactions across our 15 txid-logged rails remain strictly verified on-chain via our desk `kaspad` Evidence A scan.
2. **`OpBlake2s` attribution caveat:** The `10,404` `OpBlake2s` submissions from our secondary chained runner did not record individual txids in Stage 4's output schema. While our runner observed zero RPC rejects and the node mempool drained to `0`, without per-txid matching we cannot strictly distinguish on-chain mining from mempool eviction under `411–475 sompi/mass` congestion. Per-txid logging for this rail was added for Stage 5.
3. **Transition label and scanner upgrades:** The `229,956` figure counts **non-coinbase UTXO transitions** (excluding coinbase creations). In addition, Stage 4's scanner ran prior to our `(startHash, endSink]` half-open boundary fix, `mergeSetRedsHashes` queuing, and `removedChainBlockHashes` reorg-guard upgrades (all carried into Stage 5; Stage 4 observed `0` red blocks).
