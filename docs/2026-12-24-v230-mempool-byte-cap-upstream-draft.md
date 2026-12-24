> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# Draft for upstream: `kaspad` mempool byte-cap panic (`validate_and_insert_transaction.rs:123`)

> **Draft only, kept in our own repo.** Nothing here has been opened as an issue or pull request on `kaspanet/rusty-kaspa`. Prepared with **Grok Bot** on 24 Dec 2026 from our Kaspa Testnet-10 (TN10) observations. Full investigation log: [history-of-runs/2026-12-24-v230-mempool-byte-cap-investigation.md](../history-of-runs/2026-12-24-v230-mempool-byte-cap-investigation.md).

---

## Existing upstream PR (`kaspanet/rusty-kaspa#1150`)

After drafting this note, an independent read-only audit pointed out that **`kaspanet/rusty-kaspa` PR [#1150](https://github.com/kaspanet/rusty-kaspa/pull/1150)** (*"mempool: remove orphan copy on tx pool insert"*, by `atharaldsen`, opened 14 Oct 2026, updated 19 Dec 2026, still open and unmerged) already addresses this exact dual-membership mechanism with a smaller, cleaner upstream fix:

- 4 lines in `mining/src/mempool/validate_and_insert_transaction.rs` (unconditionally calling `self.orphan_pool.remove_orphan(&transaction_id, false, TxRemovalReason::Unorphaned, "")?` before `add_transaction`, without changing `remove_transaction.rs` or `TxRemovalReason`), plus
- an owner check in `mining/src/mempool/model/utxo_set.rs` (`MempoolOutpointSpenders::remove_transaction`) so removing a stale spender cannot unindex a current owner, plus
- three regression tests in `mining/src/manager_tests.rs`.

**How this TN10 note adds to PR #1150:** PR #1150's test and earlier reference focus on the transaction-**count** side of the assert (`maximum_transaction_count`). Our 24 Dec 2026 TN10 runs hit the exact same assert (`validate_and_insert_transaction.rs:123:13`) on the **byte-cap** side (`mempool_size_limit`) on both our desk node (`1,000,000,000 B` cap, twice) and our P2P-only Mini PC node (`400,000,000 B` cap, `0` RPC inflow). Maintainers should prefer PR #1150 over the 3-file patch sketch below; the value here is field evidence on `v2.3.0` (`2607c46`) under byte-cap pressure.

## Summary and scope

Under sustained mempool byte-cap pressure, `kaspad` can hit the fatal `assert!` in `mining/src/mempool/validate_and_insert_transaction.rs:123` and stop — not on every byte-cap burst (eviction succeeded for 1–2 minutes before each abort), but when `MakingRoom` eviction picks a ready transaction that still has a stale copy in `orphan_pool`. Because `remove_transaction` removes only the orphan copy and returns early, the transaction pool stays over `mempool_size_limit`. For the live TN10 aborts, the logs do not name the individual evicted txid, so our claim is **same assert, same magnitude, mechanism reproduced**.

- **Scope:** node availability only. We make no consensus claim and no vulnerability claim.
- **Observed on 24 Dec 2026 (TN10, Windows 11 Pro hosts):** our desk node on `kaspad v2.3.0` (default `--ram-scale=1.0`, `1,000,000,000` B cap) at `06:54:52` and again at `18:27:54`; our Mini PC node, also `kaspad v2.3.0` (`--ram-scale=0.4`, `400,000,000` B cap), at `06:55:11`, `19.2 s` after the desk. The Mini PC received **no** transactions via RPC (`in: 0 via RPC`), so ordinary P2P relay is enough to reach it.
- **Source:** reproduced on unmodified `v2.3.0` (commit `2607c46`); `master` pointed at the same commit when we checked.
- All times are Brussels local time.

## Observed panic lines (sanitized)

All three end at `panicked at mining\src\mempool\validate_and_insert_transaction.rs:123:13`:

```text
desk, morning, 06:54:52.340:  Transactions in mempool: 5974, max: 1000000, mempool bytes size: 1000056112, max: 1000000000
Mini, morning, 06:55:11.586:  mempool bytes size 400,083,566 against max 400,000,000 (1,737 transactions); in: 0 via RPC
desk, evening, 18:27:54.969:  Transactions in mempool: 6057, max: 1000000, mempool bytes size: 1000143961, max: 1000000000
```

In each case the byte count is only slightly over the cap (`+56,112`, `+83,566` and `+143,961` B), which fits one transaction whose bytes were not freed by eviction.

## Root cause

Line numbers are for unmodified `v2.3.0` (`2607c46`).

**1. A duplicate check that does not look at the orphan pool.** `mining/src/mempool/validate_and_insert_transaction.rs:149`:

```rust
    fn validate_transaction_not_duplicate(&self, transaction_id: TransactionId) -> RuleResult<()> {
        if self.transaction_pool.has(&transaction_id) {
            return Err(RuleError::RejectDuplicate(transaction_id));
        }
        Ok(())
    }
```

`post_validate_and_insert_transaction` (line 41) calls this check, then, if the transaction validates, adds it to `transaction_pool` without removing any older copy from `orphan_pool`. So if a transaction first arrives before its parent (and goes into `orphan_pool`, line 67) and then arrives again after its parent is available, through a second P2P relay or a resubmit, it ends up in both pools.

**2. Removal returns early on the orphan copy.** `mining/src/mempool/remove_transaction.rs:18-20`:

```rust
        if self.orphan_pool.has(transaction_id) {
            return self.orphan_pool.remove_orphan(transaction_id, true, reason, extra_info).map(|_| ());
        }
```

If the transaction is in both pools, only the orphan copy is removed. The `transaction_pool` copy stays, and its bytes stay in `estimated_size`.

**3. The byte-cap assertion then fails.** `validate_and_insert_transaction.rs:123`:

```rust
            assert!(
                self.transaction_pool.len() < self.config.maximum_transaction_count
                    && self.transaction_pool.get_estimated_size() + transaction_size <= self.config.mempool_size_limit,
```

`limit_transaction_count` picks the lowest-fee ready transactions to evict and assumes their bytes will be freed. If one of them is the transaction that sits in both pools, its bytes are not freed, and the assertion stops the node.

## Minimal deterministic reproduction

Add this unit test to the `tests` module at the end of `mining/src/manager_tests.rs` and run `cargo test -p kaspa-mining --lib test_repro -- --nocapture`:

```rust
         let count = mining_manager.transaction_count(TransactionQuery::TransactionsOnly);
         assert_eq!(expected_count, count, "{message} mempool transaction count: expected {}, got {}", expected_count, count);
     }

    #[test]
    fn test_repro_orphan_pool_duplicate_eviction_panic() {
        let consensus = Arc::new(ConsensusMock::new());
        let counters = Arc::new(MiningCounters::default());

        // Create parent -> victim chain; do NOT add parent to consensus yet.
        let funding_tx = create_transaction_without_input(vec![500 * SOMPI_PER_KASPA]);
        let parent_tx = create_transaction(&funding_tx, DEFAULT_MINIMUM_RELAY_TRANSACTION_FEE);
        let victim_tx = create_transaction(&parent_tx, DEFAULT_MINIMUM_RELAY_TRANSACTION_FEE);
        consensus.add_transaction(funding_tx, 1);

        // Compute victim's exact mempool_estimated_bytes when populated.
        let mut victim_mtx = MutableTransaction::from_tx(victim_tx.clone());
        victim_mtx.entries[0] = Some(UtxoEntry::new(
            parent_tx.outputs[0].value,
            parent_tx.outputs[0].script_public_key.clone(),
            1,
            false,
            None,
        ));
        let victim_size = victim_mtx.mempool_estimated_bytes();

        // Set mempool_size_limit to fit exactly one victim-sized transaction.
        let mut config =
            Config::build_default(TARGET_TIME_PER_BLOCK, false, BlockMassLimits::with_shared_limit(MAX_BLOCK_MASS), BLOCK_LANE_LIMITS);
        config.mempool_size_limit = victim_size;
        let mining_manager = MiningManager::with_config(config, None, counters);

        // Step 1: victim arrives before parent -> enters orphan_pool.
        mining_manager
            .validate_and_insert_transaction(consensus.as_ref(), victim_tx.clone(), Priority::Low, Orphan::Allowed, RbfPolicy::Allowed)
            .unwrap();
        assert_eq!(mining_manager.transaction_count(TransactionQuery::OrphansOnly), 1);
        assert_eq!(mining_manager.transaction_count(TransactionQuery::TransactionsOnly), 0);

        // Step 2: parent is now in consensus UTXO set, and victim arrives again (e.g. from another P2P peer).
        consensus.add_transaction(parent_tx, 2);
        let res2 = mining_manager.validate_and_insert_transaction(
            consensus.as_ref(),
            victim_tx.clone(),
            Priority::Low,
            Orphan::Allowed,
            RbfPolicy::Allowed,
        );
        eprintln!(
            "After 2nd insert: res={:?}, orphans={}, txs={}, est_size={}, limit={}",
            res2.as_ref().map(|_| "Ok"),
            mining_manager.transaction_count(TransactionQuery::OrphansOnly),
            mining_manager.transaction_count(TransactionQuery::TransactionsOnly),
            mining_manager.get_estimated_size(),
            victim_size,
        );

        // Step 3: a higher-feerate transaction arrives and forces byte-cap eviction of victim.
        let funding_hi = create_transaction_without_input(vec![600 * SOMPI_PER_KASPA]);
        let hi_tx = create_transaction(&funding_hi, DEFAULT_MINIMUM_RELAY_TRANSACTION_FEE * 10);
        consensus.add_transaction(funding_hi, 3);
        let res3 = mining_manager.validate_and_insert_transaction(
            consensus.as_ref(),
            hi_tx,
            Priority::Low,
            Orphan::Allowed,
            RbfPolicy::Allowed,
        );
        assert!(res2.is_ok(), "2nd insert should promote tx cleanly");
        assert!(res3.is_ok(), "high-fee eviction should succeed without panicking");
        assert_eq!(mining_manager.transaction_count(TransactionQuery::OrphansOnly), 0);
        assert_eq!(mining_manager.transaction_count(TransactionQuery::TransactionsOnly), 1);
        assert!(mining_manager.get_estimated_size() <= victim_size);
        eprintln!(
            "After high-fee insert: res={:?}, orphans={}, txs={}, est_size={}, limit={}",
            res3.as_ref().map(|_| "Ok"),
            mining_manager.transaction_count(TransactionQuery::OrphansOnly),
            mining_manager.transaction_count(TransactionQuery::TransactionsOnly),
            mining_manager.get_estimated_size(),
            victim_size,
        );
    }
```

Output on unmodified `v2.3.0` (`2607c46`), seen on the first try and again when we re-ran it on 24 Dec:

```text
After 2nd insert: res=Ok("Ok"), orphans=1, txs=1, est_size=514, limit=514
thread 'manager_tests::tests::test_repro_orphan_pool_duplicate_eviction_panic' panicked at mining/src/mempool/validate_and_insert_transaction.rs:123:13:
Transactions in mempool: 2, max: 1000000, mempool bytes size: 1028, max: 514
```

After the second insert the output shows `orphans=1, txs=1`: the same transaction is in both pools.

## Proposed minimal patch (3 files)

```diff
diff --git a/mining/src/mempool/model/tx.rs b/mining/src/mempool/model/tx.rs
index c01503a..2739e73 100644
--- a/mining/src/mempool/model/tx.rs
+++ b/mining/src/mempool/model/tx.rs
@@ -76,6 +76,7 @@ pub(crate) struct TransactionPostValidation {
 }
 
 #[derive(PartialEq, Eq)]
+#[derive(Clone, Copy)]
 pub(crate) enum TxRemovalReason {
     Muted,
     Accepted,
diff --git a/mining/src/mempool/remove_transaction.rs b/mining/src/mempool/remove_transaction.rs
index 0b75437..1875d82 100644
--- a/mining/src/mempool/remove_transaction.rs
+++ b/mining/src/mempool/remove_transaction.rs
@@ -16,7 +16,7 @@ impl Mempool {
         extra_info: &str,
     ) -> RuleResult<()> {
         if self.orphan_pool.has(transaction_id) {
-            return self.orphan_pool.remove_orphan(transaction_id, true, reason, extra_info).map(|_| ());
+            self.orphan_pool.remove_orphan(transaction_id, true, reason, extra_info)?;
         }
 
         if !self.transaction_pool.has(transaction_id) {
diff --git a/mining/src/mempool/validate_and_insert_transaction.rs b/mining/src/mempool/validate_and_insert_transaction.rs
index d286938..3eda7e1 100644
--- a/mining/src/mempool/validate_and_insert_transaction.rs
+++ b/mining/src/mempool/validate_and_insert_transaction.rs
@@ -131,6 +131,14 @@ impl Mempool {
             );
         }
 
+        // Enforce disjointness between orphan_pool and transaction_pool: if this transaction
+        // was previously orphaned and is now validated via another arrival/path, drop the stale
+        // orphan entry before inserting into transaction_pool so future MakingRoom evictions
+        // cannot hit the orphan_pool branch and leave transaction_pool over mempool_size_limit.
+        if self.orphan_pool.has(&transaction_id) {
+            self.orphan_pool.remove_orphan(&transaction_id, false, TxRemovalReason::Unorphaned, "")?;
+        }
+
         // Add the transaction to the mempool as a MempoolTransaction and return a clone of the embedded Arc<Transaction>
         let accepted_transaction =
             self.transaction_pool.add_transaction(transaction, virtual_daa_score, priority, transaction_size)?.mtx.tx.clone();
```

- `validate_and_insert_transaction.rs`: before adding a validated transaction to `transaction_pool`, drop any stale copy from `orphan_pool`. `TxRemovalReason` is already imported in this file.
- `remove_transaction.rs`: remove the early `return`, so a removal also cleans `transaction_pool` if the transaction is there too (a second safeguard).
- `model/tx.rs`: `TxRemovalReason` is passed by value to `remove_orphan` and then used again later in `remove_transaction`, so it needs `Clone, Copy`.

**Verification** (`cargo test -p kaspa-mining --lib`, Linux sandbox):

```text
After 2nd insert: res=Ok("Ok"), orphans=0, txs=1, est_size=514, limit=514
After high-fee insert: res=Ok("Ok"), orphans=0, txs=1, est_size=514, limit=514
test result: ok. 53 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.91s
```

(Our re-run on 24 Dec gave the same `53 passed; 0 failed`, in `0.96s`.)

This is only one possible approach. If maintainers would rather reject the second arrival in `validate_transaction_not_duplicate` when the transaction is already in `orphan_pool` (for example with `RejectDuplicateOrphan`, which `manager.rs` already has a match arm for), instead of or in addition to this, that is of course fine. We are happy to adjust the test to whatever approach is preferred. No reply needed; we are sharing this in case it is useful.

## Follow-up validation

- **Standalone repro script** (available now): [2026-12-24-v230-mempool-byte-cap-repro.sh](2026-12-24-v230-mempool-byte-cap-repro.sh). Needs only `git` and Rust `1.95+`; it clones `v2.3.0`, adds the unit test, shows the panic on stock `v2.3.0`, and with `--apply-patch` applies the 3-file patch and runs the full `kaspa-mining` library suite.
- **Patched `v2.3.0` mixed-workload validation run, live log** (in progress, targeting within a few hours): [2026-12-24-v230-patched-mempool-validation-run.md](../history-of-runs/2026-12-24-v230-patched-mempool-validation-run.md). A separate patched binary on our Windows 11 Pro desk host, with stock `kaspad v2.3.0` left untouched. No results yet.

Maintainers are welcome to follow along live if they want. No reply needed.

---

Full investigation log with the timeline, node details and other options we considered: [history-of-runs/2026-12-24-v230-mempool-byte-cap-investigation.md](../history-of-runs/2026-12-24-v230-mempool-byte-cap-investigation.md).
