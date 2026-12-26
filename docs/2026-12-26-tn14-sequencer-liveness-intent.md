# TN14 Sequencer-Liveness Program — Intent, Threat Model, and Two-Phase Plan

- **Logged at:** `2026-12-26 19:14:00` (Europe/Brussels)
- **Network:** Kaspa Testnet-14 (`TN14`, `kaspad v2.3.0-tn14.1`) — strictly testnet only, never mainnet
- **Tooling & Environment:** Orchestrated with **Grok Bot** across two **Windows 11 Pro** machines (Desk PC and Mini PC, each running one synced TN14 `kaspad` node) plus one **Linux** host running a third synced TN14 `kaspad` node and burst sender, with two-way adversarial cross-audits performed by local **Grok Build**

---

## Why We Are Running This (Not Spam for Fun)

We are not sending heavy traffic to TN14 for fun or to chase vanity transaction-per-second numbers.

The engineering question behind `tn-master` is concrete: if Kaspa serves as a permissionless base-layer sequencer for critical infrastructure or high-stakes applications — where real users, covenants, data payloads, and post-quantum transactions depend on timely inclusion — **how does the network hold up when a well-funded adversary attempts a short, intense, protocol-valid disruption?**

### Realistic Attacker Incentives (Threat Model)
We frame our burst tests around three concrete, realistic incentives that could motivate a short, high-spend disruption attempt on a production network:
1. **Direct network disruption:** degrading liveness, spiking confirmation latency, or stalling block/mempool processing while critical applications rely on Kaspa as a sequencer.
2. **Financial shorting around the attack window:** spending heavily for a concentrated 5-to-10-minute window to create visible congestion or panic while holding a short position on the asset.
3. **Targeted settlement-window censorship / griefing:** temporarily pricing out or delaying time-sensitive transactions (such as oracle updates, bridge settlements, or covenant state transitions) past a deadline.

Sustained steady-state runs (such as our 60-minute Stage 7 and 75-minute Stage 8 runs at ~`314 tx/s` across 26 mixed rails with 0 node crashes and 0 reorgs) already establish that `kaspad` handles long mixed workloads cleanly. A concentrated 5-minute multi-machine burst tests the sharper adversarial cost curve: **how much fee must an attacker burn per 5-minute burst, and how much fee does a legitimate sequencer transaction actually need to land reliably anyway?**


In our view, this testing also fits naturally alongside Kaspa's proposed **PQAI** (Post-Quantum and Post-AI) direction being tested on TN14: as hash-based post-quantum signatures (such as `WOTS+C` and `SLH-DSA`) and larger transaction sizes are evaluated on TN14, measuring how the network handles concentrated bursts, fee-market pressure, and sequencer inclusion liveness feels like a practical complement to that work. Beyond AI-assisted cryptanalysis, the "AI" side of PQAI also has an operational dimension: measuring how much sustained, protocol-valid congestion a single operator assisted by AI tooling and modest multi-machine compute can coordinate.

---

## How We Execute It (Two-Phase Discipline)

Because our 26-rail mixed baseline (including SilverScript covenants, payloads, and active TN14 post-quantum opcodes) is already proven across 60–75 minute runs, we split Stage 9 into two disciplined phases:

### Phase 1 — Perfect and Prove the 3-Machine 5-Minute Burst (3× Consecutive)
1. **Calibration & focus:** concentrate exclusively on perfecting the 3-machine regular-transaction burst sender across **Desk PC + Mini PC + Linux host simultaneously** at maximum sustainable rate, running only lightweight timed sequencer canary probes (`canary_1x`, `canary_5x`, `canary_25x`) alongside it so we isolate burst mechanics and measure pre-burst, during-burst, and post-burst inclusion latency cleanly.
2. **Economic & latency accounting:** for every 5-minute burst, log:
   - Actual mined transactions (Evidence A from our own synced `kaspad` nodes)
   - Canary inclusion latency (`p50`, `p90`, `p95`, `p99`, `max` in both wall-clock seconds and DAA blocks), confirmation %, and eviction/starvation rate per fee tier
   - **Attacker cost vs. defender cost:** total `tKAS` fees burned by the 3-machine burst sender vs. the fee paid by `1x` / `5x` / `25x` canary transactions to get included
3. **Gate:** once one clean 5-minute burst works at full power, prove **three clean, consecutive 5-minute bursts in a row** with **full network recovery (`mempool = 0`) between each burst**, independently verified on both synced nodes and cross-audited two-way with local Grok Build.

### Phase 2 — The Big Story (Only After Phase 1 Passes 3×)
1. Start all 26 mixed rails (P2PK, 32 KB / 64 KB payloads, all 6 SilverScript covenant rails, and active TN14 post-quantum/math opcodes) plus the `1x` / `5x` / `25x` sequencer canary probes and let them run **50 minutes sustained**.
2. Layer repeated **5-minute (or 10-minute) 3-machine adversarial bursts** on top — burst, recover, burst again — measuring whether repeated disruption waves degrade inclusion latency, mempool recovery, or canary confirmation under realistic mixed network load.

---

## Verification, Transparency, and Guardrails

- **Evidence A only:** we never claim throughput or inclusion from local `submitTransaction` acceptance or third-party explorers; every number is counted directly from accepted non-coinbase transactions in our own synced `kaspad` virtual chain (`getVirtualChainFromBlock`), with a post-window tail check.
- **Two-way adversarial cross-audit:** every published run report is adversarially audited by local Grok Build against raw artifacts, and every Grok Build finding is cross-checked by Grok Bot. Confirmed errors are corrected openly via erratum commits.
- **Testnet only, protocol-valid load only:** all live runs target TN14 exclusively and broadcast only protocol-valid transactions. Never mainnet.
- **Additional verification:** Additional internal verification work is in progress; public summaries follow our usual cross-audit and disclosure process.
- **Responsible disclosure:** if any local audit or run uncovers a suspected `kaspad` crash or security vulnerability, we keep details strictly local and follow `kaspanet/rusty-kaspa/SECURITY.md` privately before publishing anything here.

If any of this public TN14 testing feels like noise to maintainers or testnet node operators, please let us know and we will stop or adjust immediately.
