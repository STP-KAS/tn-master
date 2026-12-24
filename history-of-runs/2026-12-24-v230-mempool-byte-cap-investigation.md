> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# Root-cause investigation: `kaspad v2.3.0` mempool byte-cap panic (24 Dec 2026, run with Grok Bot)

This page records our root-cause investigation, deterministic reproduction, and sandbox fix verification for the `kaspad v2.3.0` mempool byte-cap panic (`mining/src/mempool/validate_and_insert_transaction.rs:123`) that stopped both of Grok Build's 12-hour rails runs on 24 Dec 2026 (Findings 267–270: [morning abort](2026-12-24-v230-rails-12h-aborted.md), [restart](2026-12-24-v230-rails-12h-restart.md), [repeat abort](2026-12-24-v230-rails-12h-repeat-abort.md)).

Run with **Grok Bot** (distinct from Grok Build, which ran Findings 267–270) across our Linux sandbox, our Windows 11 Pro desk host (24-thread Intel i7, 31.7 GB RAM, read-only inspection only), and our Windows 11 Pro Mini PC (AMD Ryzen 5 5500U, 11.89 GB RAM, read-only inspection only). No node binaries, configs, scripts, or data directories were modified on either Windows host, and no transactions were broadcast.

Upstream issue and patch draft (prepared with Grok Bot, draft only, not opened on `kaspanet/rusty-kaspa`): [docs/2026-12-24-v230-mempool-byte-cap-upstream-draft.md](../docs/2026-12-24-v230-mempool-byte-cap-upstream-draft.md).

---

## Summary of findings

1. **Root cause (confirmed in `rusty-kaspa v2.3.0` and still present on upstream `master`):** Two interacting defects in `kaspa-mining` allow a single transaction to exist in **both** `orphan_pool` and `transaction_pool` simultaneously, which breaks `MakingRoom` eviction under `mempool_size_limit` and trips the fatal `assert!` at `validate_and_insert_transaction.rs:123`:
   - `validate_transaction_not_duplicate` (`validate_and_insert_transaction.rs:149`) only checks `self.transaction_pool.has(&transaction_id)` and never checks `self.orphan_pool.has(&transaction_id)`. Furthermore, `post_validate_and_insert_transaction` never removes a stale entry from `orphan_pool` before inserting the validated transaction into `transaction_pool`.
   - `Mempool::remove_transaction` (`remove_transaction.rs:18`) checks `if self.orphan_pool.has(transaction_id) { return self.orphan_pool.remove_orphan(...).map(|_| ()); }` and **returns early** without removing the transaction from `transaction_pool` or subtracting its bytes from `transaction_pool.estimated_size`.
   - When the mempool reaches `mempool_size_limit` (`1,000,000,000` bytes at `--ram-scale=1.0` on desk; `400,000,000` bytes at `--ram-scale=0.4` on Mini), `limit_transaction_count` selects a lowest-feerate ready transaction `T` to evict and assumes `T`'s bytes will be freed. If `T` is also in `orphan_pool`, `remove_transaction` deletes `T` from `orphan_pool` only, returns `Ok(())`, leaves `T` inside `transaction_pool`, and the `assert!` at line 123 panics and kills `kaspad`.
2. **What triggered the 2-minute spike to the byte cap:** On the morning run, an external P2P wave of large transactions (`in: 778–1,005 via P2P` per 10 s, up from `~125/10 s`) hit TN10 starting at `06:51:45`, raising mergeset size (`1.7 -> 5.03`) and transient mass (`~525k -> ~618k`) while our six rails kept submitting at full speed with no mempool backpressure. Both the desk node (`1 GB` cap) and the Mini PC (`400 MB` cap, `0` RPC submits, `100%` P2P) entered sustained eviction and panicked `19.2 s` apart. The evening repeat hit the same byte-cap eviction regime at `18:26:51` and panicked at `18:27:54.969`.
3. **Deterministic reproduction:** An 80-line Rust unit test diff on unmodified `rusty-kaspa v2.3.0` (commit `2607c46`) reproduced the exact panic at `mining/src/mempool/validate_and_insert_transaction.rs:123:13` on the first try (`Transactions in mempool: 2, max: 1000000, mempool bytes size: 1028, max: 514`).
4. **Candidate fix verified in sandbox:** Enforcing pool disjointness before `add_transaction` in `validate_and_insert_transaction.rs` plus removing the early `return` in `remove_transaction.rs` (with `Clone, Copy` on `TxRemovalReason`) passed all `53 / 53` `kaspa-mining` unit tests, including the new regression test.

---

## Dated investigation log (24 Dec 2026, Brussels local time)

### 19:22–19:26 — Desk PC and Mini PC panic logs & node state (read-only)

We inspected the actual `kaspad` error and info logs, process state, RAM, disk, and data directories on both Windows hosts without modifying anything.

**Exact panic lines recorded on disk:**

| Host | Time (Brussels) | `--ram-scale` | Count (incl. incoming) | `mempool bytes size` | `max` | Overshoot | Avg bytes / tx | RPC vs P2P inflow |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Desk PC (morning) | `06:54:52.340` | `1.0` (default) | `5,974` / `1,000,000` | `1,000,056,112` | `1,000,000,000` | `+56,112 B` | `~167.4 KB` | RPC `~4,500–5,100/10s`, P2P `~310–477/10s` |
| Mini PC (morning) | `06:55:11.586` | `0.4` | `1,737` / `400,000` | `400,083,566` | `400,000,000` | `+83,566 B` | `~230.3 KB` | RPC `0/10s`, P2P `~2,620–4,975/10s` |
| Desk PC (evening) | `18:27:54.969` | `1.0` (default) | `6,057` / `1,000,000` | `1,000,143,961` | `1,000,000,000` | `+143,961 B` | `~165.1 KB` | RPC `~4,375–4,674/10s`, P2P `~475–517/10s` (last two 10 s samples; earlier `18:25:31–18:26:21` was `660–788/10s`) |

All three panics fired at the exact same location:
`thread 'tokio-runtime-worker' panicked at mining\src\mempool\validate_and_insert_transaction.rs:123:13`

**Crucial clue from the Mini PC:** The Mini PC received **zero** transactions via RPC (`in: 0 via RPC` in every 10-second log line). That immediately ruled out any hypothesis dependent on `Priority::High` RPC transactions or high-priority revalidation (`update_revalidated_transaction`). The bug triggers on pure `Priority::Low` P2P traffic alone.

**2-minute spike forensics (desk & Mini info logs):**
- **Morning onset (`06:49:05–06:54:52`):** Through `06:51:35`, desk P2P inflow was steady at `112–133` txs per 10 s, RPC at `~5,100–6,100` per 10 s, `~65–69 TPB`, mergeset `~1.6–2.1`, transient mass `~506k–536k`. Starting at `06:51:45`, P2P inflow jumped `222 -> 778 -> 982 -> 984 -> 1,004 -> 1,005` per 10 s; mergeset rose to `5.03`, transient mass hit `617,965`, throughput dipped from `~550 u-tps` to `246–310 u-tps`, and byte-cap eviction began at `06:52:35` (`73`, then `915`, `700`, and `250–407` every 10 s until the panic at `06:54:52.340`). On the Mini PC, byte-cap eviction began at `06:52:07` (`183`, then `684`, `449`, `89–295` every 10 s) until the panic at `06:55:11.586`.
- **Evening onset (`18:23:01–18:27:54`):** Steady through `18:24:51` (`117–137` via P2P per 10 s, `~530–588 u-tps`). At `18:25–18:26`, rail throughput dropped (`521 -> 469 -> 373` on the watch log), eviction started at `18:26:51` (`96`, `301`, `432`, `416`, `442`, `328`, `383` per 10 s), and desk panicked `3 s` after the last line at `18:27:54.969`.

**Node startup flags & data directories (sanitized):**
- **Desk PC:** `kaspad v2.3.0` restarted at `18:40:22` on the existing TN10 private data directory (`119.56 GB` total on disk, `utxoindex` enabled, default `--ram-scale=1.0` -> `1,000,000,000` B mempool cap, working set `~3.83 GB` idle after rebuild).
- **Mini PC:** `kaspad v2.3.0` restarted at `08:10:25` on its TN10 data directory (`201.70 GB` total, `159.10 GB` free on `C:`, `11.89 GB` RAM with `1.27 GB` free while `kaspad` holds `~5.0 GB` working set). Startup flags include `--testnet --netsuffix=10 --ram-scale=0.4 --async-threads=8 --utxoindex`.

### 19:26–19:29 — Grok Build run scripts & mempool settings (read-only)

We inspected Grok Build's `phase6c-specs.json`, `run-phase6c.mjs`, `worker-phase6c.mjs`, and `watch_rail12h.ps1`:
- `phase6c-specs.json` (`rail12h`): `bulk_32kb` (38 lanes), `argent` (2x320), `ksd_swap` (2x320), `tictactoe` (2x320), `ksd_mint` (29), `agenc` (19); all `feeRate: 200`, `pipe: 1`, `durationSec: 43200`.
- `run-phase6c.mjs`: polls `getInfo().mempoolSize` every `500 ms` only to track `peakMempool`. Its safety tripwire checks only `!isSynced`, `ramFreeGb < 2.0`, and `cFreeGb < 40.0`. There is **no mempool count or byte-size backpressure**, and no pause/throttle when mempool rises from `2,000` toward `6,000`.

### 19:29–19:33 — `rusty-kaspa v2.3.0` source analysis

We cloned `kaspanet/rusty-kaspa` at tag `v2.3.0` (commit `2607c46`) into our Linux sandbox and verified that `master` still has the identical `validate_and_insert_transaction.rs` and `transactions_pool.rs`.

**Config & CLI flags (`mining/src/mempool/config.rs`, `kaspad/src/args.rs`):**
- `DEFAULT_MAXIMUM_TRANSACTION_COUNT = 1_000_000`
- `DEFAULT_MEMPOOL_SIZE_LIMIT = 1_000_000_000` (1 GB)
- `Config::apply_ram_scale(ram_scale)` multiplies both by `ram_scale.min(1.0)` — so `--ram-scale` can only **lower** the cap (e.g. `0.4 -> 400,000,000` B on Mini) and cannot raise it above `1 GB`. There is **no separate CLI flag** for `mempool_size_limit`.

**Exact failure mechanism:**
1. In `validate_and_insert_transaction.rs:93-132`:
   - `let transaction_size = transaction.mempool_estimated_bytes();`
   - `let txs_to_remove = self.transaction_pool.limit_transaction_count(&transaction, transaction_size)?;`
   - `limit_transaction_count` (`transactions_pool.rs:228-295`) iterates `ready_transactions.ascending_iter()` (filtered to `Priority::Low`) and returns `txs_to_remove` once `self.estimated_size + transaction_size - selection_overall_size <= self.config.mempool_size_limit`.
   - Next, `validate_and_insert_transaction.rs:97-112` calls `self.remove_transaction(x, true, TxRemovalReason::MakingRoom, ...)?` for each `x` in `txs_to_remove`.
   - Line 123 then runs `assert!(self.transaction_pool.len() < maximum_transaction_count && self.transaction_pool.get_estimated_size() + transaction_size <= mempool_size_limit, ...)`.
2. For line 123 to panic after `limit_transaction_count` returned `Ok(txs_to_remove)`, the bytes actually subtracted from `self.transaction_pool.estimated_size` during the loop must be **strictly less** than `selection_overall_size`.
3. Why that happens:
   - When a transaction `T` arrives before its parent, it is placed into `self.orphan_pool` (`validate_and_insert_transaction.rs:67`).
   - If `T` arrives again (duplicate P2P relay, RPC resubmit, or concurrent lock-free validation in `manager.rs:322`) after its parent is in UTXO/mempool, `validate_transaction_not_duplicate` (`validate_and_insert_transaction.rs:149`) only checks `self.transaction_pool.has(&id)` — **not** `self.orphan_pool.has(&id)` (even though `manager.rs:460` has a dead match arm expecting `RuleError::RejectDuplicateOrphan` from pre-validation).
   - `post_validate_and_insert_transaction` inserts `T` into `self.transaction_pool` without removing `T` from `self.orphan_pool`. Now `T` lives in **both pools simultaneously** (until orphan expiry, 60 s).
   - When byte-cap eviction selects `T` in `txs_to_remove`, `Mempool::remove_transaction` (`remove_transaction.rs:18-20`) hits:
     ```rust
     if self.orphan_pool.has(transaction_id) {
         return self.orphan_pool.remove_orphan(transaction_id, true, reason, extra_info).map(|_| ());
     }
     ```
     It removes `T` from `orphan_pool` and **returns early** with `Ok(())`, leaving `T` inside `transaction_pool` and leaving `transaction_pool.estimated_size` unchanged.
   - Line 123 sees `estimated_size + transaction_size > mempool_size_limit` (overshooting by up to `T`'s estimated byte size) and panics.

### 19:33–19:35 — Deterministic reproduction & candidate fix verification (Linux sandbox)

**Reproduction on unmodified `rusty-kaspa v2.3.0` (`2607c46`):**
We added unit test `test_repro_orphan_pool_duplicate_eviction_panic` to `mining/src/manager_tests.rs` that sets `config.mempool_size_limit = victim_size` (`514` B), inserts `victim_tx` before its parent (into `orphan_pool`), adds the parent to `ConsensusMock`, inserts `victim_tx` a second time (putting it into `transaction_pool` while still in `orphan_pool`), and then inserts a higher-fee transaction.

Observed output on unmodified `v2.3.0`:
```text
After 2nd insert: res=Ok("Ok"), orphans=1, txs=1, est_size=514, limit=514
thread 'manager_tests::tests::test_repro_orphan_pool_duplicate_eviction_panic' panicked at mining/src/mempool/validate_and_insert_transaction.rs:123:13:
Transactions in mempool: 2, max: 1000000, mempool bytes size: 1028, max: 514
```

**Candidate patch tested in sandbox:**
1. `mining/src/mempool/validate_and_insert_transaction.rs`: before `self.transaction_pool.add_transaction(...)`, if `self.orphan_pool.has(&transaction_id)`, remove the stale orphan entry with `self.orphan_pool.remove_orphan(&transaction_id, false, TxRemovalReason::Unorphaned, "")?`.
2. `mining/src/mempool/remove_transaction.rs`: remove the early `return` in the `if self.orphan_pool.has(transaction_id)` branch so removal always cleans `transaction_pool` too if present (defense in depth).
3. `mining/src/mempool/model/tx.rs`: derive `Clone, Copy` on `TxRemovalReason`.

Observed output after patch (`cargo test -p kaspa-mining --lib`):
```text
After 2nd insert: res=Ok("Ok"), orphans=0, txs=1, est_size=514, limit=514
After high-fee insert: res=Ok("Ok"), orphans=0, txs=1, est_size=514, limit=514
test result: ok. 53 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.91s
```

---

## Proposed fixes & mitigations (not yet applied to desk or Mini)

### Layer A — Node config / startup flags
- **What flags can do today:** Nothing can raise `mempool_size_limit` above `1 GB` because `apply_ram_scale` clamps with `ram_scale.min(1.0)` and there is no `--max-mempool-bytes` flag. On the Mini PC (`--ram-scale=0.4` -> `400 MB`), raising `--ram-scale` toward `0.6` would give slightly more headroom before eviction starts, **only if RAM permits** (Mini currently has `1.27 GB` free RAM, so raising `--ram-scale` there risks OOM and is **not** recommended).
- **Verdict:** Config flags cannot fix the panic; they only shift the byte threshold where eviction starts.

### Layer B — Upstream `rusty-kaspa` code patch (recommended real fix)
- Apply the 3-file patch verified above (enforce disjointness on promotion into `transaction_pool` + remove early `return` in `remove_transaction.rs`), accompanied by the deterministic regression test `test_repro_orphan_pool_duplicate_eviction_panic`.
- **Pushback / tradeoffs:**
  - Already tracked upstream in open PR [`kaspanet/rusty-kaspa#1150`](https://github.com/kaspanet/rusty-kaspa/pull/1150) (`atharaldsen`, opened 14 Oct 2026, updated 19 Dec 2026, still unmerged). The bug is still present on `master` (`2607c46`) and can crash a node whose mempool hits `mempool_size_limit` when eviction selects a ready transaction that still has a stale orphan copy — including non-sending public nodes like our Mini PC.
  - Running a locally patched `kaspad` binary on our Mini or desk node requires compiling from `v2.3.0` + patch and keeping track of custom builds vs stock releases; we should only deploy a patched binary after review (and keep our desk datadir untouched until ready).

### Layer C — Run-script / sender backpressure guard (recommended before any future 12h run)
- Add a two-stage mempool backpressure guard to `run-phase6c.mjs` / `worker-phase6c.mjs`:
  - **Soft throttle / pause** at `mempoolSize >= 3,500` (or estimated `~600 MB` at `~165 KB/tx` average), resuming below `2,500`, so our own local rails never push a stock `v2.3.0` node into the `1 GB` eviction boundary when an external P2P wave arrives.
  - **Hard abort + sweep** tripwire if `mempoolSize >= 5,000` for `> 30 s` while synced.
- **Pushback / tradeoffs:** A sender guard protects against self-inflicted saturation during our 12-hour runs, but cannot protect a stock `v2.3.0` node from an external P2P-only flood (as proven by our Mini PC crashing with `0` RPC submits). That is why Layer B (upstream patch) is the true fix, while Layer C is good operational hygiene for long runs.

### Recommended order of action
1. Review and approve an upstream bug report / PR draft for `kaspanet/rusty-kaspa` with our minimal repro test and 3-file patch (kept private until stp approves).
2. Before running another 12-hour rails run on stock `v2.3.0`, add Layer C mempool backpressure to `run-phase6c.mjs` and sweep/reconcile the leftover wallets from the aborted `18:27` run.
3. Decide whether to test a patched `v2.3.0` binary on the Mini PC (or Linux sandbox node) first, or wait for an upstream `rusty-kaspa` fix.
