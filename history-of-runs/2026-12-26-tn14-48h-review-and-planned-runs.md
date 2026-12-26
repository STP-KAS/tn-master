> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-14; tKAS has no value.

# TN14 48-hour review and planned upcoming runs (26 Dec 2026, logged with Grok Bot)

This page logs what happened upstream on our public rusty-kaspa reports over the last 48 hours, what we checked in the open fix pull requests, a short summary of our two TN14 work streams from those 48 hours, and the TN14 runs we plan for the coming days. It is a log and a plan, not a run result. Nothing in section 4 has been run yet.

This review and this log were done with **Grok Bot** (distinct from Grok Build). For the heavy desk-side run loops in the planned runs, we plan to use the local Grok Build CLI on the desk PC. Operating systems: Windows 11 Pro on our desk PC and our mini PC, and Linux on our helper box. All timestamps are Brussels local time, written as `YYYY-MM-DD HH:MM:SS`. GitHub times are stored in UTC and were converted by adding one hour.

Terminology: simultaneous mixed workloads are called **rails**. **Families** means only the SilverScript covenant families. We call these **runs**.

## 1. Chronological upstream GitHub activity and review log (last 48 hours)

Our public reports on [`kaspanet/rusty-kaspa`](https://github.com/kaspanet/rusty-kaspa):

| Item | Opened by | Opened (Brussels) | Subject |
|---|---|---|---|
| [Issue #1212](https://github.com/kaspanet/rusty-kaspa/issues/1212) | STP-KAS | 2026-12-24 23:07:10 | `OrphanPool::remove_redeemers_of` is a no-op for transaction-pool parents, leaving stale cached UTXOs in orphans after RBF |
| [PR #1150](https://github.com/kaspanet/rusty-kaspa/pull/1150) | atharaldsen | 2026-10-14 23:07:47 | mempool: remove orphan copy on tx pool insert |
| [Issue #1215](https://github.com/kaspanet/rusty-kaspa/issues/1215) | STP-KAS | 2026-12-25 13:15:14 | txrelay dynamic P2P throttling disabled by a reversed `saturating_sub` |
| [Issue #1216](https://github.com/kaspanet/rusty-kaspa/issues/1216) | STP-KAS | 2026-12-25 13:15:15 | `BlockBody::estimate_mem_bytes()` omits `tx.payload.len()` |
| [Issue #1219](https://github.com/kaspanet/rusty-kaspa/issues/1219) | STP-KAS | 2026-12-25 15:38:29 | `check_sequence_lock` wraps `UNACCEPTED_DAA_SCORE` |
| [Issue #1220](https://github.com/kaspanet/rusty-kaspa/issues/1220) | STP-KAS | 2026-12-25 15:38:30 | `feerate_stats` divides by `storage_mass()`, returning inf/NaN in verbose fee estimation |

### Timeline

| Time (Brussels) | Where | What happened |
|---|---|---|
| 2026-12-25 12:21:58 | [#1150](https://github.com/kaspanet/rusty-kaspa/pull/1150) | We posted our local devnet validation of #1150 and reported two `limit_transaction_count` eviction edge cases. |
| 2026-12-25 12:50:50 | fork PR | cleond415-prog committed the fix for the two edge cases (`a15e945`). |
| 2026-12-25 12:53:03 | [atharaldsen/rusty-kaspa#2](https://github.com/atharaldsen/rusty-kaspa/pull/2) | cleond415-prog opened fork PR #2 against the #1150 branch, with a regression test for each case. |
| 2026-12-25 12:53:17 | #1150 | cleond415-prog thanked STP-KAS for the validation and the two edge cases and linked fork PR #2. |
| 2026-12-25 13:43:18 | fork PR #2 | Commit `0adfedd`: an unrelated CI fix for the `Check no_std` job (Rust 1.101 clippy on `kaspa-addresses`). |
| 2026-12-25 13:49:48 | fork PR #2 | cleond415-prog explained that `0adfedd` is unrelated to the mempool change. |
| 2026-12-25 18:42:18 | #1150 | atharaldsen thanked STP-KAS for the devnet run, confirmed both edge cases are real, and asked to keep #1150 to the orphan-copy fix and move the new fix upstream against `master`. |
| 2026-12-25 18:42:19 | fork PR #2 | atharaldsen confirmed both cases check out and said the fix should be reviewed upstream on its own. |
| 2026-12-25 18:42:20 | fork PR #2 | Closed without merging. |
| 2026-12-25 18:48:10 | [#1221](https://github.com/kaspanet/rusty-kaspa/pull/1221) | Commit `29f421f`. |
| 2026-12-25 18:50:02 | #1221 | cleond415-prog opened #1221 against `master`: "fix(mining): do not evict high-priority redeemers when making room". |
| 2026-12-25 18:57:54 | #1221, round 1 | atharaldsen asked to drop two tests and two relay helpers copied from #1150, and asked about checking the feerate of the whole evicted set. |
| 2026-12-25 19:02:21 | #1221 | Commit `3c999c9`: copied tests dropped; a root is skipped if any redeemer pays a higher feerate than the newcomer (per-redeemer check). |
| 2026-12-25 19:02:42 | #1221 | cleond415-prog reported the change. |
| 2026-12-25 19:12:23 | #1221, round 2 | atharaldsen showed that the per-redeemer check adds a pinning case: a large low-fee parent with a tiny high-fee child can no longer be evicted below the child's own feerate. Proposed comparing against the combined feerate of the set. |
| 2026-12-25 19:17:28 | #1221 | Commit `baae964`: combined feerate (total fee / total normalized mass of root plus redeemers). |
| 2026-12-25 19:17:55 | #1221 | cleond415-prog reported the change and the added pinning test `test_evict_large_low_fee_parent_with_tiny_high_fee_child`. |
| 2026-12-25 19:24:05 | #1221, round 3 | atharaldsen verified `baae964`: `kaspa-mining` 56/56, the byte-limit pinning repro now accepted as on `master`, and #1221 combined with #1150 passes 60/60 (production code merges cleanly, only the appended tests conflict). Asked for `cargo fmt` and a description update. |
| 2026-12-25 19:28:14 | #1221 | Commit `6b616f7`: `cargo fmt`. |
| 2026-12-25 19:28:36 | #1221 | cleond415-prog reported the fmt fix. |
| 2026-12-25 19:32:36 | #1221 | atharaldsen verified `6b616f7`: fmt and clippy pass, `kaspa-mining` 56/56, "Looks good to me", and noted the description still needed updating. |
| 2026-12-25 19:36:22 | #1221 | PR `updated_at`. The description now covers the combined check and the four tests, so it was most likely updated then. |
| 2026-12-26 04:15:55 | [#1229](https://github.com/kaspanet/rusty-kaspa/pull/1229) | Commit `46ace47e`. |
| 2026-12-26 04:16:03 | #1229 | montrose opened #1229: "Fix inf/NaN feerates in verbose fee estimate", with "Fixes #1220. Thanks to @STP-KAS for the report." |
| 2026-12-26 10:19:57 | our check | `kaspa-mining` library tests on #1221: 56 passed, 0 failed. |
| 2026-12-26 10:21:10 | our check | `kaspa-mining` library tests on #1229: 54 passed, 0 failed; `cargo fmt` check clean. |
| 2026-12-26 10:21:33 | our check | Local probe tests on `master`, #1150 and #1221 (scratch clone only, not committed). |

### Status

Checked at 2026-12-26 10:22 and again at 2026-12-26 10:30:36:

| Item | State |
|---|---|
| PR #1150 | Open, not merged |
| PR #1221 | Open, not merged, waiting for maintainer review |
| PR #1229 | Open, not merged, no review comments yet |
| fork PR atharaldsen/rusty-kaspa#2 | Closed without merging (2026-12-25 18:42:20) |
| Issues #1212, #1215, #1216, #1219, #1220 | All open, 0 comments each. Only #1220 has a fix PR (#1229). |

## 2. Code-verified check of the open fix PRs and follow-up checks

We read the diffs on a fresh clone (`master` `2607c462`, #1229 head `46ace47e`, #1221 head `6b616f70`, #1150 head `3550f8d5`) and ran the `kaspa-mining` tests and a few local probe tests on our Linux helper box.

### PR #1229 (verbose fee estimate, fixes #1220)

- The verbose estimate now builds a `MutableTransaction` for each template transaction and calls `MutableTransaction::calculated_feerate`, which uses the normalized mass (the largest of compute, transient and storage mass), the same formula the mempool uses.
- If a feerate is not finite (`inf` or `NaN`), or the template is empty or coinbase-only, the three values stay at the `-1` default.
- The non-verbose fee estimate already used the normalized mass and is unchanged.
- We found no other place in `mining/src` that divides by storage mass alone.
- `kaspa-mining` library tests: 54/54 passed at 2026-12-26 10:21:10; fmt clean.
- Minor notes, not bugs: if any single template transaction has a non-finite feerate, all three values become `-1` instead of skipping only that transaction; and the unit tests use `ConsensusMock`, so the real mass calculator path is not exercised by them.
- Planned check: call the verbose fee estimate on a local devnet node with a real node build, including a mixed template, and compare with the non-verbose buckets.

### PR #1221 (redeemer eviction)

- Count cap and byte cap both go through `limit_transaction_count`, so both get the same high-priority skip and combined feerate check.
- The redeemer set includes all descendants, and our probe with a high-priority grandchild showed #1221 keeps the chain while `master` and #1150 evicted it.
- `kaspa-mining` library tests: 56/56 passed at 2026-12-26 10:19:57.
- The three review rounds are consistent with each other and with the code.
- **Gap A (checked by a local probe, not a regression):** at `mining/src/mempool/model/transactions_pool.rs:269-273`, if a ready root's own feerate is above the newcomer's, the scan returns `RejectMempoolIsFull` before the combined feerate of that root plus its descendants is checked. In our probe (root feerate `149,253.73`, child feerate `103.96`, combined about `1,573`, newcomer `49,751.24`) the newcomer was rejected. `master` and #1150 behave the same way, so #1221 does not make this worse; it is a case the new combined rule does not reach. It is not a crash and not a consensus issue.
- **High-priority child pinning tradeoff (checked by a local probe):** when low-fee parents have children submitted by RPC (high priority), #1221 keeps those parents even against a low-priority newcomer paying much more. This is the intended protection for RPC-submitted children, but it is a design tradeoff worth noting. On `master` and #1150 the newcomer was accepted in this probe.
- **Shared child:** in our probe where one child spends two parents, no wrong eviction happened on `master`, #1150 or #1221. A dedicated test is still planned, including the byte cap.
- #1150 and #1221 production code merges cleanly; only the appended tests in `mining/src/manager_tests.rs` conflict. #1229 merges cleanly with #1221.

Planned follow-up checks (local only):

1. Gap A, and a variant where a later root is skipped the same way.
2. High-priority grandchild chain, as a regression test candidate.
3. High-priority pinning tradeoff with a low-priority and a high-priority newcomer.
4. Shared child between two parents, for both the count cap and the byte cap.
5. #1229: one zero-mass transaction among normal ones (documents the all-or-nothing `-1` fallback), and a coinbase-only template.
6. #1221 combined with #1150: full `kaspa-mining` suite after resolving the test-file conflict.

### Other public issues

On `master` `2607c462`, #1212, #1215, #1216 and #1219 remain unaddressed, and we found no fix PR for them. #1212 is also not addressed by #1150, #1221 or #1229.

We do not plan to comment on #1229 or #1221 for now; both look ready for maintainer review.

## 3. Unified 48-hour work summary (both team streams merged)

Over these 48 hours our TN14 work ran in two streams, which we have now merged into one overview.

**Public TN14 runs and infrastructure (logged in this repo):**

- [TN10 teardown and TN14 cutover](2026-12-25-tn14-cutover.md) to `v2.3.0-tn14.1`, with a public TN14 node on the desk PC and modest CPU mining.
- [Run 1](2026-12-25-tn14-pre-mainnet-stress-run.md): `123,713` accepted non-coinbase transactions, `0` red blocks.
- [Run 2](2026-12-25-tn14-at-scale-stress-run.md): `869,304` accepted non-coinbase transactions and `272.532 MB` of payloads, `7,716` blue and `0` red blocks, across all 10 rails, all 5 SilverScript covenant families and `9,404` pure `OpBlake2s` PQ spends. Further runs were halted at 2026-12-25 17:56 so that syncing peers would not be interrupted.
- `sixpack.wtf` was moved to TN14 and its faucet was removed.
- `5,000,000` tKAS was sent to supertypo's public TN14 faucet.

**Public post-quantum study (other stream):**

- A study of `OpWotsC` ([PR #1201](https://github.com/kaspanet/rusty-kaspa/pull/1201)), `OpSphincs` ([PR #1214](https://github.com/kaspanet/rusty-kaspa/pull/1214)), `slh-dsa` and QuHash (`111,500` fuzz cases), logged in [`STP-KAS/kaspa-ots-note`](https://github.com/STP-KAS/kaspa-ots-note) and cross-logged here in [2026-12-25-tn14-pq-wots-sphincs-study.md](2026-12-25-tn14-pq-wots-sphincs-study.md).
- Build difference: that study used source builds of the `pq` branch on an isolated local node, while our public TN14 nodes run the `v2.3.0-tn14.1` release. Numbers from the two are not directly interchangeable, so we label the build for each result.
- The two streams did not overlap in commits.

**Community TN14 infrastructure noted on 25–26 Dec 2026:**

- Tiram's second DNS seeder ([PR #1222](https://github.com/kaspanet/rusty-kaspa/pull/1222)) and the Kaspa Graph Inspector for TN14 ([kgi-tn14.kaspad.net](https://kgi-tn14.kaspad.net/)).
- supertypo's TN14 explorer ([tn14.kaspa.stream](https://tn14.kaspa.stream/)) and faucet ([faucet-tn14.kaspa.stream](https://faucet-tn14.kaspa.stream/)).
- Kaspero's benchmarks on `v2.3.0-tn14.1`: SPHINCS+ (`7,856 B` signature, `305/s` best 5 s) and WOTS+C (`1,728 B` signature, `710/s`, node-limited). These are Kaspero's reported numbers; we have not re-measured them.

## 4. Planned upcoming TN14 runs (coming days, staged, not yet executed)

Nothing below has been run. Each step waits for our go-ahead, and the principle from the 2026-12-25 17:56 halt applies before every step: if peers are syncing, we do not start.

### Track A: public TN14 (`v2.3.0-tn14.1`)

Pure legitimate on-chain rails only. Throughput is counted with Evidence A: accepted non-coinbase transactions counted directly from the blocks of our own desk node over the run window. Local submit counts are never used to claim a tx/s result.

Pre-flight fixes first:

- Fix the two Run 2 Stage 3B script gaps: `priority_25x` submitted `0`, and the Stage 3B PQ rails made `321` locks and `0` spends.
- Check the mini PC free RAM. At 2026-12-26 10:20:56 it was `1,663 MB` free, below our `2.0 GB` floor, so the mini stays observer-only until this is checked. (At 2026-12-26 10:28 the mini TN14 miner was also cut from 6 to 4 threads, as logged in the [cutover log](2026-12-25-tn14-cutover.md).)
- Confirm peers are not syncing (mid-IBD) before bursts.
- Build and prove a SPHINCS+ / WOTS+C spend builder on an isolated node first, reusing the builder work from the PQ study where possible. WOTS+C keys are one-time, so each spend rotates to a fresh key.

Planned order:

| Step | Length | Content |
|---|---|---|
| Preflight | about 5 min | Syncing-peer check, node health, RAM and disk, funding, miner threads recorded |
| Smoke | 1–3 min | All rails at low lanes |
| Bursts | 5–15 min | All 10 rails and 5 covenant families, lanes raised stepwise |
| PQ mix burst | 5–15 min | Pure `OpBlake2s` spends mixed with regular rails; later SPHINCS+ and WOTS+C |
| Long run | 2–4 h | All rails, families and PQ at a modest, steady rate, with hourly checkpoints |
| Longer run (optional) | up to 8–12 h | Only if the long run is clean and we agree |

- The 10 rails: `p2pk`, `bulk_32kb`, `argent`, `ksd_swap`, `tictactoe`, `ksd_mint`, `agenc`, `payload`, `priority`, `churn`.
- The 5 SilverScript covenant families: `ArgentTicket` (`argent`), `AmmPool` (`ksd_swap`), `CovTTT` (`tictactoe`), `vault_*` (`ksd_mint`), `AgencKas` (`agenc`).
- PQ: pure `OpBlake2s` spends, plus SPHINCS+ and WOTS+C spends once built.
- Mining stays modest and CPU-only; we do not raise miner threads for these runs.

### Track B: isolated local nodes / devnet-14 only

- Full local regression and before/after checks for our 5 public issues: #1212 (fresh repro first), #1215, #1216, #1219 and #1220.
- Open fix PRs: #1150, #1221 (including the Gap A, pinning and shared-child cases, and combined with #1150), and #1229 (live verbose fee estimate on a local node).
- A few additional separate local-only items we are working on in the background, kept strictly off public peers and out of public write-ups while in progress.
- Track B runs on isolated local nodes on our Linux helper box, not against public peers.

## 5. Open decisions and next steps

- Check the mini PC free RAM before scaling up.
- Keep #1229 and #1221 free of extra comments while they wait for maintainer review and merge. A small follow-up on Gap A could be considered only after #1221 is merged.
- After extracting the reusable PQ transaction builders, prune temporary local build artifacts (about `15 GB` on our Linux helper box). We review before deleting anything.
- Public milestones and our public issues can be handed to the maintainer of `STP-KAS/kaspa-master-file` for that repo's own format. We do not edit that repo directly.

## Notes

- Mainnet was not touched. TN10 is retired.
- No wallet addresses, transaction ids, IP addresses or hostnames are included on this page.

## Update — 2026-12-26 11:26 (Testing Scope & Ori Newman's TN14 Call)

- Following Ori Newman's public TN14 announcement (`https://x.com/orinewman/status/2136461638140088690`) inviting builders to test the new QuHash UTXO commitment and the new PQ opcodes (**SPHINCS+**, **WOTS+C**, and **finite field operations**), we are adding a dedicated public TN14 stage covering SPHINCS+, WOTS+C, finite-field opcodes, and heavy UTXO-set churn alongside our multi-rail and SilverScript covenant runs.
- Policy logged at `2026-12-26 11:26:00` (Brussels): public TN14 runs stay strictly on legitimate heavy workloads; separate local-only items under private review stay strictly on isolated local devnet nodes and are never fired at public TN14 peers unless core maintainers explicitly ask us to test them there. No harm done.
