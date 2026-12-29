> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only. tKAS has no value.

# Argent translation validation, 29 December 2026

Not a chain run. Not a rate. No transaction was submitted. The public TN14 node was not used. No issue, pull request, or comment was opened on [argent-lang/argent](https://github.com/argent-lang/argent).

## What

[Argent](https://github.com/argent-lang/argent) branch `formal` at [`351525b4`](https://github.com/argent-lang/argent/commit/351525b4c19d6bee5ad5d99c81136494ea3b05e4) publishes a translation validator. The compiler proposes a SilverScript translation. The isolated crate `argent-validator` checks that translation when compilation finishes. The published plan is to extract that Rust with Aeneas and prove in Lean that acceptance implies the stated guarantees. The intended consequence is that a compiler bug fails the build instead of publishing a rejected translation. That end-to-end criterion is still open, as the next section records.

The plan is [Plan.md](https://github.com/argent-lang/argent/blob/351525b4c19d6bee5ad5d99c81136494ea3b05e4/crates/argent-validator/verification/Plan.md). The spec is [spec/README.md](https://github.com/argent-lang/argent/blob/351525b4c19d6bee5ad5d99c81136494ea3b05e4/crates/argent-validator/verification/spec/README.md). The claims are [Review.lean](https://github.com/argent-lang/argent/blob/351525b4c19d6bee5ad5d99c81136494ea3b05e4/crates/argent-validator/verification/Review.lean). [Soundness.lean](https://github.com/argent-lang/argent/blob/351525b4c19d6bee5ad5d99c81136494ea3b05e4/crates/argent-validator/verification/Soundness.lean) constructs `theorem Argent.verified`. This commit has no file at `crates/argent-validator/verification/Spec.md`.

## Count

`theorem Argent.verified : Argent.Guarantees` assigns 132 fields. Each assignment is one stated claim, and the theorem is where a proof has to be supplied. A note that pointed at this tree said 84 claims. This page uses the 132 assignments in the file at `351525b4`.

The plan says the release criterion is still open. The criterion is to derive the required property from one successful build and one successful transaction, under an explicit list of external assumptions, so that a rejected translation cannot be published by that build. The plan also says the conjunction of the separate fields does not yet prove that one compiler invocation satisfies all of them. The spec keeps SilverScript-to-opcode compilation as an assumption, with parsing, resolution, extraction, the backend, the VM, and the ledger.

## Check

Desk clock, Europe/Brussels. Rust `1.97.1`. The tree is `351525b4`. Nothing here talked to a node.

`cargo test --workspace --locked` ran from 15:35:19 to 15:37:49. Exit 0. 29 suites, 1,076 passed, 0 failed, 0 ignored.

| Suite | Passed |
| --- | ---: |
| `argent` library | 804 |
| `argentc` | 14 |
| `argent` integration tests | 150 |
| `argent-artifact` | 42 |
| `argent-genesis` | 18 |
| `argent-runtime`, including 3 doc tests | 41 |
| `argent-validator` library | 3 |
| `argent-validator` frames, routes, and rule5 | 4 |

The other four doc suites ran and contained 0 tests. The 804 library tests include 121 whose names start with `compiler::codegen::compile::validator`. All 121 passed. 118 of them are the `#[test]` functions in `src/compiler/codegen/compile/validator/tests`. That directory is the mutation set the plan keeps for rejecting a bad translation. A passing mutation test is not a Lean proof.

`cargo fmt --check --all` exited 0 from 15:40:17 to 15:40:19.

`cargo run --locked -- build examples/tickets.ag` ran from 15:39:14 to 15:39:18. Exit 0, elapsed 4.000 s. It wrote an artifact, a manifest, and Sil for Issuer and Ticket. The compile path calls `validator::check` before it returns the actors. One example build was accepted. That is not the open end-to-end criterion.

Not run on this desk: `./check.sh --full`, `cargo clippy`, and `crates/argent-validator/verification/verify.sh`. The replay script requires Linux x86_64 or aarch64, the pinned Aeneas install, and Lean 4.36.0. The proofs were not replayed here.

Earlier ArgentTicket rails executed compiled SilverScript on the testnets. Those runs do not check this validator.

**A** for the commit, the clocks, the exit codes, the suite totals, and the 132 assignments counted in `Soundness.lean`. **B** for the plan's statement that the release criterion is open and that opcode compilation stays an assumption. **C** for a replay of the Lean proofs.

Not measured: a joined top-level theorem, one transaction derived from an accepted build, or a proof replay.
