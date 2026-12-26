# TN14 Sequencer-Liveness Program — Intent, Rationale, and Two-Phase Plan

- **Logged at:** `2026-12-26 19:09:30` (Europe/Brussels)
- **Network:** Kaspa Testnet-14 (`TN14`, `kaspad v2.3.0-tn14.1`) — strictly testnet only, never mainnet
- **Tooling & Environment:** Orchestrated with **Grok Bot** across two **Windows 11 Pro** machines (Desk PC and Mini PC, each running one synced TN14 `kaspad` node) plus one **Linux** host acting as a third burst sender, with two-way adversarial cross-audits performed by local **Grok Build**

---

## Why We Are Running This (Not Spam for Fun)

We are not sending heavy traffic to TN14 for fun or to chase vanity transaction-per-second numbers.

The practical engineering question behind `tn-master` is straightforward: if Kaspa is used as a permissionless base-layer sequencer for critical infrastructure or high-stakes applications — where real users, covenants, data payloads, and post-quantum transactions depend on timely inclusion — **how does the network behave when a well-funded adversary attempts a short, intense, protocol-valid disruption?**

Sustained steady-state runs (such as our 60-minute Stage 7 and 75-minute Stage 8 runs at ~`314 tx/s` across 26 mixed rails with 0 node crashes and 0 reorgs) answer whether `kaspad` survives prolonged mixed load. They do **not** yet answer the sharper adversarial question:

> When the network is already busy carrying diverse mixed traffic, what happens to legitimate sequencing transactions if an attacker suddenly floods the mempool for 5 to 10 minutes with protocol-valid fee spikes, 64 KB payload stuffing, and eviction pressure? Are normal and moderate-fee sequencing transactions merely delayed by a few seconds, or can they be starved or evicted?

That short, concentrated burst reflects a realistic attacker cost curve far better than a uniform multi-hour trickle.

---

## What We Are Testing

We measure **sequencer liveness under protocol-valid adversarial load** by combining two layers on live TN14:

1. **Critical-Infrastructure Baseline (all 26 mixed rails from our prior TN14 stages):**
   - Standard P2PK transfers and P2SH transactions
   - 32 KB and 64 KB data payload rails
   - All 6 SilverScript covenant rails (`argent`, `ksd_swap`, `tictactoe`, `ksd_mint`, `agenc`, `bulk_32kb`)
   - Active TN14 post-quantum and math opcode rails (`OpSphincs`, `OpWotsC`, `OpBlake2s`, finite-field operations, QuHash UTXO churn)
2. **Timed Sequencer Canary Probes (`canary_1x`, `canary_5x`, `canary_25x`):**
   - Dedicated, isolated probe lanes sending timed sequencing transactions at baseline (`1x`), moderate (`5x`), and high (`25x`) fee tiers before, during, and after each adversarial burst.
   - For every probe, we measure actual on-chain inclusion latency (`p50`, `p90`, `p95`, `p99`, `max` in both wall-clock seconds and DAA blocks), confirmation percentage, and eviction/starvation rate — directly from our own synced `kaspad` nodes.
3. **Three-Machine Protocol-Valid Adversarial Bursts:**
   - Simultaneous 5-minute full-gusto bursts launched from all three of our compute hosts (Desk PC, Mini PC, and Linux host) to push real mempool congestion, fee-market competition, and eviction pressure while the baseline and canary probes continue running.

---

## How We Execute It (Two-Phase Discipline)

We follow a strict step-by-step progression rather than jumping straight to an untested marathon:

### Phase 1 — Prove the 3-Machine 5-Minute Burst (3× Consecutive)
1. Start the full all-rail baseline plus the `1x` / `5x` / `25x` sequencer canary probes and let them run for a clean pre-burst baseline window.
2. Fire a **5-minute full-gusto burst** from all three machines simultaneously while baseline and canary probes keep running.
3. Let the baseline and canary probes run post-burst through full mempool drain (`mempool = 0`), then verify every mined transaction directly from our own `kaspad` blocks (**Evidence A**, never mempool acceptance) and independently cross-verify on our second synced TN14 node.
4. **Gate:** prove **three clean, consecutive 5-minute 3-machine bursts in a row**, fixing any harness, wallet, or measurement issue between runs, and pass a two-way Grok Bot ↔ Grok Build adversarial cross-audit before advancing.

### Phase 2 — The Big Story (Only After Phase 1 Passes 3×)
1. Start all rails and sequencer canary probes and run **50 minutes sustained** to establish steady-state network activity.
2. Layer repeated **5-minute (or 10-minute) 3-machine adversarial bursts** on top — burst, recover, burst again — measuring whether repeated disruption waves degrade inclusion latency, mempool recovery, or canary confirmation over time.

---

## Verification, Transparency, and Guardrails

- **Evidence A only:** we never claim throughput or inclusion from local `submitTransaction` acceptance or third-party explorers; every number is counted directly from accepted non-coinbase transactions in our own synced `kaspad` virtual chain (`getVirtualChainFromBlock`), with a post-window tail check.
- **Two-way adversarial cross-audit:** every published run report is adversarially audited by local Grok Build against raw artifacts, and every Grok Build finding is cross-checked by Grok Bot. Confirmed errors are corrected openly via erratum commits.
- **Testnet only, protocol-valid load only:** all live runs target TN14 exclusively and broadcast only protocol-valid transactions. Never mainnet.
- **Responsible disclosure:** if any local audit or run uncovers a suspected `kaspad` crash or security vulnerability, we keep details strictly local and follow `kaspanet/rusty-kaspa/SECURITY.md` privately before publishing anything here.

If any of this public TN14 testing feels like noise to maintainers or testnet node operators, please let us know and we will stop or adjust immediately.
