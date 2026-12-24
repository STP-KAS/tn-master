# Rusty Kaspa Bug Audit, Verification, and Disclosure Playbook

*Methodology reference for our TN10 testing work (run with Grok Bot and Grok Build).*

This playbook documents our standing workflow for investigating a suspected `kaspad` or `rusty-kaspa` defect, verifying an upstream pull request, and deciding whether a finding belongs in a private security advisory or a normal public issue.

## 1. Evidence and timestamp discipline
- Back every technical claim, write-up, or GitHub report with direct, verified proof: a reproducible test, live command output, or exact source lines inspected on the target commit.
- Log second-accurate local timestamps for all checks, test runs, and observed events.
- Never declare a throughput or stability result from local `submitTransaction` mempool acceptance or third-party explorers. Always count actual mined non-coinbase transactions directly from our own `kaspad` node via `getVirtualChainFromBlock` over the run window.
- State clearly whether each step was run with Grok Bot or Grok Build, along with the operating system and exact commit hash.

## 2. Reproduce against real consensus, not only mocks
- Keep all reproduction and patch validation strictly local. Never direct crash, panic, or stress traffic at public peers.
- Whenever a suspected bug crosses mempool, orphan pool, block-template selection, or consensus boundaries, write an integration test against real `TestConsensus` (`DEVNET_PARAMS`, real Schnorr signatures) and real `MiningManager`.
- Confirm end-to-end whether consensus rejects the transaction, whether mined blocks remain `StatusUTXOValid`, and whether the transaction is dropped or lingers across repeated `get_block_template` builds.
- Keep scratch tests and logs outside the repository and leave the upstream checkout clean afterward.

## 3. Production panic and invariant sweep
- Before concluding that a fix or pull request introduces no new crashes, audit every `assert!`, `assert_eq!`, `debug_assert!`, `panic!`, `unreachable!`, `unwrap()`, and `expect()` site in the affected Rust subsystem.
- Separate production sites from test-only sites, and verify reachability under eviction, replace-by-fee, reorgs, malformed inputs, and concurrent P2P/RPC paths.

## 4. Independent read-only adversarial review
- Run a second-pair-of-eyes audit using a strictly read-only review runner (for example, Grok Build CLI restricted to `read_file`, `grep`, and `list_dir`, with shell execution and file writes disabled).
- Stage the target source files, test code, logs, and draft report in a single read-only working directory.
- Ask the reviewer to challenge every line number, symbol name, test count, edge case (such as multi-output parents, chained orphans, and lock ordering), and severity call.
- Independently verify every item the reviewer flags against the live source before updating the draft.

## 5. Safe isolated live-node validation
- Compile and run any patched `kaspad` binary in an isolated directory with its own datadir and separate local ports; never share or overwrite a stock node's datadir.
- Watch free disk space and memory continuously during IBD, `utxoindex` resync, and mixed-rail runs.
- Sweep all test wallet roles cleanly back to treasury after each pass and confirm zero non-zero working roles remain.

## 6. Classification and responsible disclosure (`SECURITY.md`)
- Always read the upstream repository's `SECURITY.md` live before posting anything.
- **Private Security Advisory:** Any suspected crash, panic, consensus break, or remote DoS affecting `master` goes privately through GitHub Security Advisories first, including all required fields (affected versions/commits, reproduction, impact, suggested fix if known, and any prior disclosure). Keep all related test outputs and follow-ups strictly local and private until maintainers coordinate disclosure.
- **Regular Public Issue / PR:** Non-security correctness or mempool hygiene defects (no crash/panic, no invalid block, no cheap DoS) can be filed as clean, modest, standalone public issues or PRs, with zero mention of any unrelated private advisory.
- Keep signal-to-noise high: avoid follow-up comments on open advisories or PRs unless maintainers ask or new material evidence changes the conclusion.
