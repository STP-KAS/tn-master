#!/usr/bin/env bash
#
# Standalone repro for the kaspad v2.3.0 mempool byte-cap panic
# (mining/src/mempool/validate_and_insert_transaction.rs:123).
#
# Prepared with Grok Bot on 24 Dec 2026 by TN10 ops, from our Kaspa Testnet-10 work.
# Companion to: docs/2026-12-24-v230-mempool-byte-cap-upstream-draft.md in STP-KAS/tn-master.
#
# What it does:
#   1. Shallow-clones https://github.com/kaspanet/rusty-kaspa.git at tag v2.3.0 and checks
#      that it is commit 2607c46.
#   2. Adds one small unit test (test_repro_orphan_pool_duplicate_eviction_panic) to
#      mining/src/manager_tests.rs and runs it. On unmodified v2.3.0 the test is expected
#      to panic at validate_and_insert_transaction.rs:123 with
#      "mempool bytes size: 1028, max: 514".
#   3. With --apply-patch: applies the proposed 3-file patch
#      (validate_and_insert_transaction.rs, remove_transaction.rs, model/tx.rs) and runs
#      the whole kaspa-mining library test suite, which is expected to show
#      "53 passed; 0 failed".
#
# Needs: git, bash, a C toolchain, and Rust 1.95 or newer (cargo). No node, no chain sync,
# no TN10 setup. The only network use is cloning rusty-kaspa and letting cargo fetch crates.
# Nothing is sent to any Kaspa network.
#
# Usage:
#   bash 2026-12-24-v230-mempool-byte-cap-repro.sh                  # step 1+2: stock panic
#   bash 2026-12-24-v230-mempool-byte-cap-repro.sh --apply-patch    # then step 3: patched
#   bash 2026-12-24-v230-mempool-byte-cap-repro.sh --clean          # remove the work dir
#
# Options:
#   --workdir DIR    where to clone (default: /tmp/kaspa-mempool-repro, or $WORKDIR)
#   --apply-patch    also apply the 3-file patch and run the full library suite
#   --clean          delete the work dir afterwards (only if this script created it)
#   -h, --help       show this help
#
# Exit code 0 means every expected outcome was seen.

set -u

REPO_URL="https://github.com/kaspanet/rusty-kaspa.git"
TAG="v2.3.0"
EXPECT_COMMIT="2607c46"
WORKDIR="${WORKDIR:-/tmp/kaspa-mempool-repro}"
APPLY_PATCH=0
CLEAN=0
MARKER=".kaspa-mempool-repro-workdir"

usage() { sed -n '2,36p' "$0" | sed 's/^# \{0,1\}//'; }

while [ $# -gt 0 ]; do
  case "$1" in
    --workdir) [ $# -ge 2 ] || { echo "error: --workdir needs a directory" >&2; exit 2; }; WORKDIR="$2"; shift 2 ;;
    --workdir=*) WORKDIR="${1#--workdir=}"; shift ;;
    --apply-patch) APPLY_PATCH=1; shift ;;
    --clean) CLEAN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "error: unknown option: $1" >&2; usage; exit 2 ;;
  esac
done

say() { printf '%s\n' "$*"; }
fail() { printf 'error: %s\n' "$*" >&2; exit 1; }

for t in git cargo rustc; do
  command -v "$t" >/dev/null 2>&1 || fail "'$t' not found. Needs git and Rust 1.95+ (cargo)."
done

RUST_VER="$(rustc --version | awk '{print $2}')"
RUST_MAJOR="${RUST_VER%%.*}"; RUST_REST="${RUST_VER#*.}"; RUST_MINOR="${RUST_REST%%.*}"
if [ "$RUST_MAJOR" -lt 1 ] || { [ "$RUST_MAJOR" -eq 1 ] && [ "$RUST_MINOR" -lt 95 ]; }; then
  fail "Rust $RUST_VER is too old; rusty-kaspa v2.3.0 needs Rust 1.95 or newer."
fi
say "Using $(rustc --version), $(cargo --version)"

SRC="$WORKDIR/rusty-kaspa"

if [ -e "$WORKDIR" ] && [ ! -e "$WORKDIR/$MARKER" ]; then
  if [ -n "$(ls -A "$WORKDIR" 2>/dev/null)" ]; then
    fail "$WORKDIR exists and was not created by this script; pick another --workdir."
  fi
fi

if [ ! -d "$SRC/.git" ]; then
  mkdir -p "$WORKDIR" || fail "cannot create $WORKDIR"
  touch "$WORKDIR/$MARKER"
  say "Cloning $REPO_URL at tag $TAG into $SRC ..."
  git clone --quiet --depth 1 --branch "$TAG" "$REPO_URL" "$SRC" || fail "clone failed"
else
  say "Reusing existing clone in $SRC"
fi

cd "$SRC" || fail "cannot enter $SRC"
GOT_COMMIT="$(git rev-parse --short=7 HEAD)"
[ "$GOT_COMMIT" = "$EXPECT_COMMIT" ] || fail "expected commit $EXPECT_COMMIT for tag $TAG, got $GOT_COMMIT"
say "Checked out tag $TAG, commit $GOT_COMMIT"

# Always start from unmodified v2.3.0, so re-runs give the same result.
git checkout --quiet -- . && git clean -fdq mining/src || fail "could not reset the clone"

TMPD="$(mktemp -d)"
trap 'rm -rf "$TMPD"' EXIT

say ""
say "== Step 1: add the repro unit test to unmodified $TAG =="
cat > "$TMPD/test.diff" <<'REPRO_TEST_DIFF_EOF'
diff --git a/mining/src/manager_tests.rs b/mining/src/manager_tests.rs
index ca1cb6a..59f27a7 100644
--- a/mining/src/manager_tests.rs
+++ b/mining/src/manager_tests.rs
@@ -1589,4 +1589,84 @@ mod tests {
         let count = mining_manager.transaction_count(TransactionQuery::TransactionsOnly);
         assert_eq!(expected_count, count, "{message} mempool transaction count: expected {}, got {}", expected_count, count);
     }
+
+    #[test]
+    fn test_repro_orphan_pool_duplicate_eviction_panic() {
+        let consensus = Arc::new(ConsensusMock::new());
+        let counters = Arc::new(MiningCounters::default());
+
+        // Create parent -> victim chain; do NOT add parent to consensus yet.
+        let funding_tx = create_transaction_without_input(vec![500 * SOMPI_PER_KASPA]);
+        let parent_tx = create_transaction(&funding_tx, DEFAULT_MINIMUM_RELAY_TRANSACTION_FEE);
+        let victim_tx = create_transaction(&parent_tx, DEFAULT_MINIMUM_RELAY_TRANSACTION_FEE);
+        consensus.add_transaction(funding_tx, 1);
+
+        // Compute victim's exact mempool_estimated_bytes when populated.
+        let mut victim_mtx = MutableTransaction::from_tx(victim_tx.clone());
+        victim_mtx.entries[0] = Some(UtxoEntry::new(
+            parent_tx.outputs[0].value,
+            parent_tx.outputs[0].script_public_key.clone(),
+            1,
+            false,
+            None,
+        ));
+        let victim_size = victim_mtx.mempool_estimated_bytes();
+
+        // Set mempool_size_limit to fit exactly one victim-sized transaction.
+        let mut config =
+            Config::build_default(TARGET_TIME_PER_BLOCK, false, BlockMassLimits::with_shared_limit(MAX_BLOCK_MASS), BLOCK_LANE_LIMITS);
+        config.mempool_size_limit = victim_size;
+        let mining_manager = MiningManager::with_config(config, None, counters);
+
+        // Step 1: victim arrives before parent -> enters orphan_pool.
+        mining_manager
+            .validate_and_insert_transaction(consensus.as_ref(), victim_tx.clone(), Priority::Low, Orphan::Allowed, RbfPolicy::Allowed)
+            .unwrap();
+        assert_eq!(mining_manager.transaction_count(TransactionQuery::OrphansOnly), 1);
+        assert_eq!(mining_manager.transaction_count(TransactionQuery::TransactionsOnly), 0);
+
+        // Step 2: parent is now in consensus UTXO set, and victim arrives again (e.g. from another P2P peer).
+        consensus.add_transaction(parent_tx, 2);
+        let res2 = mining_manager.validate_and_insert_transaction(
+            consensus.as_ref(),
+            victim_tx.clone(),
+            Priority::Low,
+            Orphan::Allowed,
+            RbfPolicy::Allowed,
+        );
+        eprintln!(
+            "After 2nd insert: res={:?}, orphans={}, txs={}, est_size={}, limit={}",
+            res2.as_ref().map(|_| "Ok"),
+            mining_manager.transaction_count(TransactionQuery::OrphansOnly),
+            mining_manager.transaction_count(TransactionQuery::TransactionsOnly),
+            mining_manager.get_estimated_size(),
+            victim_size,
+        );
+
+        // Step 3: a higher-feerate transaction arrives and forces byte-cap eviction of victim.
+        let funding_hi = create_transaction_without_input(vec![600 * SOMPI_PER_KASPA]);
+        let hi_tx = create_transaction(&funding_hi, DEFAULT_MINIMUM_RELAY_TRANSACTION_FEE * 10);
+        consensus.add_transaction(funding_hi, 3);
+        let res3 = mining_manager.validate_and_insert_transaction(
+            consensus.as_ref(),
+            hi_tx,
+            Priority::Low,
+            Orphan::Allowed,
+            RbfPolicy::Allowed,
+        );
+        assert!(res2.is_ok(), "2nd insert should promote tx cleanly");
+        assert!(res3.is_ok(), "high-fee eviction should succeed without panicking");
+        assert_eq!(mining_manager.transaction_count(TransactionQuery::OrphansOnly), 0);
+        assert_eq!(mining_manager.transaction_count(TransactionQuery::TransactionsOnly), 1);
+        assert!(mining_manager.get_estimated_size() <= victim_size);
+        eprintln!(
+            "After high-fee insert: res={:?}, orphans={}, txs={}, est_size={}, limit={}",
+            res3.as_ref().map(|_| "Ok"),
+            mining_manager.transaction_count(TransactionQuery::OrphansOnly),
+            mining_manager.transaction_count(TransactionQuery::TransactionsOnly),
+            mining_manager.get_estimated_size(),
+            victim_size,
+        );
+    }
+
 }
REPRO_TEST_DIFF_EOF
cat > "$TMPD/fix.diff" <<'REPRO_FIX_DIFF_EOF'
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
REPRO_FIX_DIFF_EOF

git apply --verbose "$TMPD/test.diff" || fail "could not add the repro test"
say "Added test_repro_orphan_pool_duplicate_eviction_panic to mining/src/manager_tests.rs"

say ""
say "== Step 2: run the repro test on stock $TAG (a panic here is the expected result) =="
cargo test -p kaspa-mining --lib test_repro_orphan_pool_duplicate_eviction_panic -- --nocapture > "$TMPD/stock.log" 2>&1
STOCK_RC=$?
cat "$TMPD/stock.log"

STOCK_OK=0
if [ "$STOCK_RC" -ne 0 ] \
   && grep -q 'panicked at mining/src/mempool/validate_and_insert_transaction.rs:123:13' "$TMPD/stock.log" \
   && grep -q 'mempool bytes size: 1028, max: 514' "$TMPD/stock.log"; then
  STOCK_OK=1
fi

say ""
if [ "$STOCK_OK" -eq 1 ]; then
  say "RESULT step 2: reproduced. Stock $TAG panicked at validate_and_insert_transaction.rs:123:13 (mempool bytes size: 1028, max: 514)."
else
  say "RESULT step 2: NOT reproduced as expected (cargo exit code $STOCK_RC). See the log above."
fi

PATCH_OK=1
if [ "$APPLY_PATCH" -eq 1 ]; then
  say ""
  say "== Step 3: apply the proposed 3-file patch and run the kaspa-mining library tests =="
  git apply --verbose "$TMPD/fix.diff" || fail "could not apply the 3-file patch"
  cargo test -p kaspa-mining --lib -- --nocapture > "$TMPD/patched.log" 2>&1
  PATCH_RC=$?
  cat "$TMPD/patched.log"
  PATCH_OK=0
  if [ "$PATCH_RC" -eq 0 ] \
     && grep -q 'test result: ok\. 53 passed; 0 failed' "$TMPD/patched.log" \
     && grep -q 'After 2nd insert: res=Ok("Ok"), orphans=0, txs=1' "$TMPD/patched.log"; then
    PATCH_OK=1
  fi
  say ""
  if [ "$PATCH_OK" -eq 1 ]; then
    say "RESULT step 3: with the 3-file patch, the repro test passes and the suite shows 53 passed; 0 failed."
  else
    say "RESULT step 3: NOT as expected (cargo exit code $PATCH_RC). See the log above."
  fi
else
  say ""
  say "(Run again with --apply-patch to also test the proposed 3-file patch.)"
fi

if [ "$CLEAN" -eq 1 ]; then
  cd /
  if [ -e "$WORKDIR/$MARKER" ]; then
    rm -rf "$WORKDIR"
    say "Removed $WORKDIR"
  fi
fi

say ""
if [ "$STOCK_OK" -eq 1 ] && [ "$PATCH_OK" -eq 1 ]; then
  say "Done: every expected outcome was seen."
  exit 0
fi
say "Done: at least one expected outcome was not seen."
exit 1
