# PR #1233 study and merged sighash-cache measurement, 28 Dec 2026

> **Disclaimer:** Experimental. We are just trying this. See [`DISCLAIMER.md`](../DISCLAIMER.md). Testnet-14 (`TN14`) only; `tKAS` has no value; nothing here is a mainnet result or advice. **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

- **When:** 2026-12-28, desk, local Grok Build. The in-process measurement ran from 17:13 to 17:16 Europe/Brussels (16:13 to 16:16 UTC).
- **OS and toolchain:** Windows 11 Pro, Rust `1.97.1`, Cargo `1.97.1`. `CARGO_PROFILE_RELEASE_LTO=false`. No CPU affinity. The already-running public TN14 `kaspad` and its 8-thread CPU miner stayed up the whole time. We did not restart them.
- **Source measured:** `kaspanet/rusty-kaspa` branch `tn14` at `546fd3cde8b0d6c3204818e4ec6d19b0649c3297`, the merge of PR [#1233](https://github.com/kaspanet/rusty-kaspa/pull/1233). Shallow clone, `git rev-parse HEAD` matched that commit before the tests.
- **Certainty:** **A** = this desk ran it and the process exited 0. **B** = read from source or from an earlier log. **C** = our reading of what that does and does not show.

## 1. The question

The X post [2137569518918504615](https://x.com/KASPAglobal/status/2137569518918504615) (Kaspa, `@KASPAglobal`, 2026-12-28 15:21:02 UTC = 16:21:02 Europe/Brussels) says rusty-kaspa #1233 merged into `tn14` on 27 Dec, that it caches signature hashes per input and sighash type, that it allows concurrent cache init, and that it adds block-sized `OpSigHash` benchmarks, with credit to `@rossku`. There was no picture. The post text above is what we fetched.

**Did we test that?** Partly. We had already exercised `OpSigHash` (`0xdc`) and we had already benchmarked an earlier commit of the same pull request. We had not measured the cache that actually merged. This page is that measurement. It is an in-process bench on the merged commit. It is not a public TN14 inclusion rate.

## 2. What upstream merged, and who reported it

PR [#1233](https://github.com/kaspanet/rusty-kaspa/pull/1233), *"Cache signature hashes per input and sighash type"*, was opened by `someone235` (Ori Newman) at 2026-12-27 07:15:33 UTC (08:15:33 Europe/Brussels) against `tn14`. The pull request body thanks `@RossKU` for reporting the issue. We searched `kaspanet/rusty-kaspa` issues and pull comments for a write-up by `RossKU` and did not find one. The public credit is the pull request body, the merge commit message, and a heart reaction from `RossKU` on the pull request. We do not have a timestamp for the report itself. A local `RossKU` branch we already had, `pq-checksig` at `10b0db8` (2026-12-08), is a different txscript change. It is not this pull request.

The merged history is three commits, then the merge:

| Commit | Time (UTC) | What it says |
| --- | --- | --- |
| `250701150f8c627784d7df88871e73104f228620` | 2026-12-27 07:15:50 | First public head we benchmarked. Parent `650f712c`. Cache inside the sighash helper, including a concurrent slot per input and sighash type. This commit is not the merge. |
| `61c7c8679ffc0404002c5825a5ba20f3a1c1bc37` | committed 2026-12-27 11:18:35 | Same message as the first head, rewritten onto the branch that merged. |
| `2930818b517a5a28ba4fc9dc5af1db3105cd84e3` | committed 2026-12-27 11:18:35 | Moves the cache into the script engine. Keeps transaction-wide `SigHashReusedValues` unchanged. |
| `b4dc7890394fdf9b011a0c9b32280543874e440b` | 2026-12-27 11:23:36 | Removes bench artifacts. This is the commit `michaelsutton` approved. |
| `546fd3cde8b0d6c3204818e4ec6d19b0649c3297` | 2026-12-27 12:15:12 | Merge into `tn14`. `origin/tn14` was still this commit when we fetched it on 28 Dec. |

`michaelsutton` approved `b4dc7890` at 2026-12-27 11:31:31 UTC (12:31:31 Europe/Brussels) with an empty review body. Our comment on the pull request is one minute earlier, 2026-12-27 11:30:08 UTC (12:30:08 Europe/Brussels), and it reports benchmarks of `25070115`, not of `b4dc7890` or of the merge.

The X post describes the first design. The merged tree is the second design. We read `546fd3cd` before timing it.

- The engine stores `sighash_cache: SmallVec<[(SigHashType, Hash); 1]>` (`crypto/txscript/src/lib.rs`). The comment there says the VM is bound to one input, so the key is the sighash flag only.
- `execute_script` clears that cache at the start of every script.
- `cached_schnorr_signature_hash` returns the stored digest for that flag, or computes it once and stores it.
- `OpSigHash` (`0xdc`) and Schnorr `OpCheckSig` both go through that function. `OpSphincs` does not. It checks the 32-byte hash already on the stack.
- `consensus/core/src/hashing/sighash.rs` on this commit has no per-input sighash cache and no `OnceLock` slot. Transaction-wide reused values are the older hashes (previous outputs, sequences, outputs, payload). Concurrent init of one shared per-input cache is not in the merged code.
- `check_scripts` uses a parallel iterator when a transaction has more than one input (`CHECK_SCRIPTS_PARALLELISM_THRESHOLD` is 1). Each input builds its own engine, so each input has its own cache. That is concurrent validation of separate caches, not concurrent init of one cache.

## 3. What we had already done, with dates

These are earlier records. This evening's bench does not rewrite them.

| When (Europe/Brussels) | UTC | What | Cache? |
| --- | --- | --- | --- |
| 2026-12-17 17:00 | 16:00 | PR [#1199](https://github.com/kaspanet/rusty-kaspa/pull/1199) merged as `db206130` (`Add OpSphincsPlus and OpSigHash`). A commit inside that pull request, `300f15b3` (2026-12-14 18:15 Europe/Brussels), is titled "Don't charge extra for OpSigHash". | Opcode exists. No cache. |
| 2026-12-25, study logged in `kaspa-ots-note` | same calendar day | Isolated loopback study on `pq` `e5fdb3e5`, then `045eb46a`. Pass 17 / Finding 45 (`775dc75`) measured repeated `OpSigHash` on an isolated node and described a local cache-and-pricing patch. [Our note](2026-12-25-tn14-pq-wots-sphincs-study.md). | Our local patch. Not PR #1233. Not `@rossku`'s report. |
| 2026-12-27 12:26, commit `cdb023c` | 11:26 | [Audit](2026-12-27-tn14-pr1233-sighash-cache-audit.md) of open commit `25070115` against base `e14645cb`. Grok Bot on Linux ran the benches. Grok Build on desk cross-read the diff. 7,056 / 7,056 bit-for-bit checks. `sighash_density` medians on that commit, under `nice -n 10` with a miner running, included `single_tx_max_calls` 4,966.36 ms to 29.31 ms. | First design only. The follow-up that moved the cache had not been measured. |
| 2026-12-27 12:30 | 11:30 | The same summary was posted on the pull request by `STP-KAS`. | Same commit, `25070115`. |
| 2026-12-28 07:55 | 06:55 | `kaspa-master-file` sweep `d39efef` (origin/main later `a190808`) records `tn14` tip `546fd3cd` and lists #1233. There is no commit titled as a 27 Dec sweep. | A pin, not a test. |
| 2026-12-28 morning reports | same morning | [Baseline](2026-12-28-tn14-quhash-pq-opcodes-baseline.md) (about 10:17–11:01), [closed multi-rail](2026-12-28-tn14-desk-closed-multirail.md), [desk scale](2026-12-28-tn14-quhash-pq-scale-desk.md), [Mini scale](2026-12-28-tn14-quhash-pq-scale-mini.md). Public and closed nodes were `kaspad 2.3.0-tn14.1`, release tag `e14645cb` (2026-12-25 12:59:45 UTC). That tag is before the merge. `cargo test -p kaspa-txscript --lib` on source `546fd3cd` was 177 passed, 0 failed, 3 ignored, including the two sighash tests. The scale page says the density bench was not run and no dense `OpSigHash` transaction was built or submitted. The baseline page says PR #1233 was not re-verified in that run. | Unit tests of the merged source. The running binary does not contain the cache. One `OpSigHash` inside a WOTS+C or SPHINCS+ spend is an incidental opcode call, on the uncached binary. |

The live desk binary is still that release. Its log line is `kaspad v2.3.0-tn14.1`. The file was last written 2026-12-25 13:44 Europe/Brussels. The process that was already running had started at 09:09:30 Europe/Brussels today and was still alive after this bench. We did not replace it.

An existing triage note of ours discusses `OpSigHash` pricing. It is not re-printed here. We did not run that note's trigger on public TN14, and we did not open a new advisory. PR #1233 does not change script-unit prices. The unit test on `546fd3cd` still expects 32 script units per pushed digest.

## 4. Why this was not a public TN14 burst

The behavior we still had not measured was the merged cache under repeated `OpSigHash`, mixed sighash flags, concurrent input validation, and block-sized workloads.

Sending those dense scripts at public TN14 would have exercised the release binary, which does not contain the cache. That is the expensive path the 25 Dec isolated study already measured, and the safety line for this task is that an unpatched trigger of that kind does not go on public TN14. The bench below uses the merged source, in this process, with no peer connection and no submission.

So this run has no Evidence A count, no second-node intersection, and no own-fleet tx/s. Submitted transactions: 0. Accepted transactions: 0. tKAS spent by this run: 0. Confirmation p50 / p90 / p95 / p99 / max, in wall-clock seconds and in DAA blocks: not applicable. Eviction: not applicable. Fees: the bench builds synthetic transactions with zero outputs, so their input value is a fee only inside the process. Nothing was relayed.

Disk on C: was 52.86 GB free at the start of the study, 50.94 GB free when the release bench started, and 49.71 GB free when this page was written. The 15 GB floor was not approached. No devnet datadir was created.

## 5. What we ran on the merged commit (A)

### Unit tests

`cargo test --locked -p kaspa-txscript --lib test_sighash_opcode`

Finished by 17:15:02 Europe/Brussels (16:15:02 UTC). Debug profile. Compile about 1 m 30 s. Test time 0.00 s.

| Test | Result |
| --- | --- |
| `test_sighash_opcode_matches_checksig_for_each_flag` | ok |
| `test_sighash_opcode_caches_each_flag_per_script` | ok |

2 passed, 0 failed, 178 filtered out. The second test is the cache regression: twelve `OpSigHash` calls covering the six allowed flags twice must read the populated input six times, not twelve, and a later script starts cold so that `OpCheckSig` can reuse the digest `OpSigHash` just stored. That is the merged behavior. It passed on this machine.

### Block-sized bench

`cargo bench --locked -p kaspa-txscript --bench sighash_density -- --samples 11`

Release bench profile, LTO off. Started 17:15:10 Europe/Brussels (16:15:10 UTC). Finished 17:16:30 Europe/Brussels (16:16:30 UTC). Exit 0. Compile about 1 m 01 s. The fixtures and the sequential timer are the upstream bench at `crypto/txscript/benches/sighash_density.rs` on `546fd3cd`. One untimed pass runs before the 11 samples. The median is the middle value of the 11 sorted samples. Only `TxScriptEngine::execute` is inside the sequential timer. Setup is outside it. Every sample checked that the script units used matched the fixture. All of those checks passed.

The parallel columns are not upstream. We added a local timer on the same fixtures: for each transaction, inputs run together, each on its own engine, sharing one `SigHashReusedValuesSync` the way `check_scripts` does. Engine setup stays outside that timer too. The script-unit check still runs. This is concurrent validation of separate per-input caches. It is not a restoration of the `OnceLock` cache from `25070115`.

The public node and the miner were using the machine. Absolute milliseconds are for that shared desk, not for an idle pinned core. Upstream's own note on this commit reports different medians on a different CPU. We are not calling that a regression or a speedup.

| Workload | Version | Txs / inputs | `OpSigHash` calls | Sequential median (ms) | Sequential min–max (ms) | Parallel median (ms) | Parallel min–max (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `single_tx_max_calls` | 1 | 1 / 1,000 | 249,776 | 114.407 | 91.685–129.907 | 7.973 | 6.466–8.886 |
| `block_max_calls` | 1 | 5 / 4,620 | 373,389 | 161.023 | 130.761–195.771 | 6.579 | 6.332–6.770 |
| `block_four_flags` | 1 | 5 / 4,620 | 307,140 | 133.916 | 104.981–163.212 | 5.915 | 5.704–6.190 |
| `block_six_flags` | 1 | 5 / 4,620 | 276,160 | 152.566 | 112.429–180.225 | 6.528 | 6.250–6.842 |
| `large_spk_fixed` | 1 | 1 / 44 | 216,262 | 101.615 | 75.579–110.837 | 3.990 | 3.587–4.125 |
| `large_spk_six_flags` | 1 | 1 / 46 | 159,608 | 79.088 | 54.611–91.897 | 3.486 | 3.292–3.846 |
| `legacy_block_max_calls` | 0 | 5 / 4,798 | 381,081 | 175.848 | 136.158–198.677 | 15.470 | 12.220–19.403 |
| `block_prime_six` | 1 | 5 / 4,620 | 361,649 | 164.082 | 135.022–195.764 | 7.154 | 6.918–7.386 |
| `legacy_prime_six` | 0 | 5 / 4,798 | 371,483 | 191.293 | 154.626–212.808 | 15.244 | 12.244–21.177 |
| `legacy_six_flags` | 0 | 5 / 4,798 | 285,566 | 156.422 | 119.612–174.539 | 11.742 | 10.560–15.581 |

`EqualAll` repeats one flag (`SIG_HASH_ALL`), so later calls in that script hit the cache. `RotateFour` and `RotateSix` mix four or all six allowed flags. `PrimeSix` takes the five non-ALL flags once per script, then the dense ALL chain. `large_spk_*` pads locking scripts toward 10,000 bytes. Compute mass on `single_tx_max_calls` was 499,994 and transient mass 216,376, storage mass 0. The block workloads printed compute mass 499,950 to 499,999 and transient mass 999,800 to 999,996. Those are the bench's own mass lines.

We did not rebuild `kaspad` from `546fd3cd`, and we did not mine these transactions. A same-host before/after against tag `e14645cb` was not run today. The 27 Dec before/after numbers stay attached to commit `25070115` on Linux. They are not a measurement of `546fd3cd`.

## 6. Answer

- **Incidental `OpSigHash`:** yes. WOTS+C and SPHINCS+ spends on 28 Dec call it once per input. Those spends ran on `kaspad 2.3.0-tn14.1`, which does not contain this cache. They show the opcode is accepted. They do not show cache hits.
- **The cache in the X post's first sense (per-input slots, concurrent init):** measured on 27 Dec for commit `25070115` only. That design was replaced before the merge. It is not what `546fd3cd` runs.
- **The merged cache:** the unit test shows repeated flags in one script do not recompute, and that the cache is cleared on the next script. The bench shows the upstream block-sized workloads execute on that cache, sequentially and with per-input parallelism, on this desk, at the times in the table.
- **Public TN14 at-scale inclusion of those workloads:** not run. The live binary predates the merge, and we are not putting the dense pattern on the public network while that is true.

If a number here looks off, or this note is noise, please say so and we will stop adding to it.
