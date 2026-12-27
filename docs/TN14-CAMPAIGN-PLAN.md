> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa testnets only; tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.

# TN14 Campaign Plan — Active Target-Oriented Sequence

- **Logged at:** `2026-12-26 23:53` (Europe/Brussels)
- **Network:** Kaspa Testnet-14 (`TN14`) — strictly testnet only, never mainnet
- **Rules:** [docs/STANDING-RULES.md](STANDING-RULES.md) (Gate 0 check, Rule 25). This page adds no new standing rules.
- **Related:** [TN14 sequencer-liveness intent](2026-12-26-tn14-sequencer-liveness-intent.md) · [run index](../history-of-runs/README.md)

## Target-Oriented Sequence (no time locks, Standing Rule 26)

Each step stays open until its target is verified and cross-audited, or until both Grok Bot and local Grok Build independently prove with audited evidence that no untried tooling lever remains (Rule 26 exit condition). Then we move straight to the next step. There are no artificial deadlines.

1. **Finish Chapter 1: Stage 9B** — complete the live 50-minute 26-rail + PQ baseline with the synchronized 3-machine bursts, run dual-node Evidence A v3 and the two-way cross-audit, and publish `history-of-runs/2026-12-26-tn14-track-a-stage9b-50m.md`.
2. **Wave 3 (`3,000+ tx/s` sustained target)** — audit transaction mass and sig-ops, peer routing, and cross-block duplicate overlap with local Grok Build; push until `3,000+ tx/s` sustained is verified, or until both Grok Bot and Grok Build independently prove no untried tooling lever remains under current protocol/hardware constraints; then publish the audited report. Leaving this step under the second condition is not a network-limit claim (Rule 8): we record the highest observed rate under that setup and tooling.
3. **Implement and soak-test the additional rails** — build out the additional rails on top of the new Wave 3 baseline under Standing Rule 22 (`0` address overlap across Desk, Mini, Linux, and canary lanes); soak-test them under the heavy-congestion multi-rail + PQ profile, logging throughput, fees, canary `p50`/`p90`/`p95`/`p99`/`max` confirmation times, and node stability (Rule 9); cross-audit with Grok Build; and publish the verified report.
4. **Post-Stage-9 public write-ups** — update [`ADVICE-TO-DEVELOPERS.md`](../ADVICE-TO-DEVELOPERS.md) and publish our evidence-backed PQAI / testnet-to-mainnet advice for Kaspa core contributors (strictly sanitized, with zero unpatched private security details). Published 2026-12-27: updated [`ADVICE-TO-DEVELOPERS.md`](../ADVICE-TO-DEVELOPERS.md) and [`docs/2026-12-27-tn14-pqai-and-core-advice.md`](2026-12-27-tn14-pqai-and-core-advice.md).
5. **Chapter 2: Isolated local security verification** — run stock-vs-patched scale tests on isolated local nodes only, under our full heavy-congestion multi-rail + PQ profile; complete two-way Grok Bot ↔ Grok Build cross-audits; and stage any responsible-disclosure drafts for operator review before anything is posted. This work stays strictly off public repos and live networks (Rules 14–15). Any new security finding or track that surfaces along the way is handled the same cautious way.
6. **Morning brief & steady-state readiness** — keep all three TN14 nodes and wallets warm and funded (Rule 19), monitor open upstream GitHub threads, and leave a concise brief for the next campaign.

## Follow-up Study: Solutions at Scale

### Two-Phase Arc

- **Phase A (Active — Disruption & Measurement):** Prove and quantify how sustained, protocol-valid heavy congestion (mixed multi-rail + covenant families + PQAI load) affects mempool pressure, fee curves, confirmation latency, and node stability on TN14.
- **Phase B (Follow-up — Solutions at Scale):** Build, simulate, and stress-test concrete mitigations across two parallel workstreams, comparing them head-to-head so we bring tested engineering options — not just problem statements — to Kaspa core contributors and infrastructure operators. All security-sensitive or unpatched protocol work is staged strictly on isolated local nodes and cross-audited with local Grok Build before any public disclosure (Rules 14, 15).

### Parallel Track 1 — Application-Layer Mitigations (Operator Responsibility)

- *Core question:* How far can critical-infrastructure operators running on Kaspa shield high-value sequencing without changing consensus or protocol rules?
- *Mechanisms to test:* Adaptive fee-bidding & priority-tier escalation curves, deterministic retry & replacement (RBF) policies, multi-peer / multi-node broadcast diversity, pre-split isolated UTXO pools per lane, real-time canary probes & automated congestion alerting, and application-level batching / fallback SLAs (letting low-priority or meme traffic wait while high-value sequencing clears).
- *Testable hypotheses & simulation plan:* Replay our heavy-congestion multi-rail + PQ profile on TN14 and isolated local nodes while running instrumented defender clients across multiple fee-policy strategies, measuring exact defender-vs-attacker `tKAS` cost ratios and sustained survival.
- *Success criteria:* Quantified `p50`/`p90`/`p95`/`p99`/`max` confirmation latency, `<1%` (or exact measured) eviction/drop rate for shielded priority traffic during full-fleet bursts, and clear cost-per-hour curves showing where operator-side mitigation holds and where it breaks down.

### Parallel Track 2 — Protocol-Layer Protections (Core Responsibility)

- *Core question:* Should Kaspa core include native congestion protections in mempool policy, block-template construction, or fee/mass accounting — and what are the tradeoffs for permissionlessness, censorship resistance, and DoS surface?
- *Mechanisms to evaluate & simulate:* Mempool fairness & anti-starvation admission/eviction policies, cross-block template diversity to reduce duplicate-copy waste under parallel DAG mining, compute-mass / sig-op / heavy-script accounting under PQ + covenant load, fee-market smoothing, and bounded priority/resource-isolation primitives (explicitly weighing complexity and neutrality risks).
- *Testable hypotheses & simulation plan:* Stock-vs-patched isolated local node runs under the exact same heavy-congestion multi-rail + PQ load profile (no public-network exposure for unpatched code), independently reproduced and cross-audited by Grok Bot and local Grok Build.
- *Success criteria:* Measurable improvement in priority confirmation latency, mempool stability, or duplicate-copy efficiency under sustained load with zero consensus regressions, zero new DoS vectors, and clean verification of permissionless neutrality.

### Synthesis & Governance Gate

- Compare Track 1 vs. Track 2 on latency under attack, defender cost, node health, and permissionless tradeoffs; bring audited findings and solutions to stp for review before any upstream proposal or disclosure.

## Why We Are Testing This (and What We Add)

1. **If it is provable on testnet with protocol-valid transactions, it is possible on mainnet:** Sustaining heavy congestion using only valid protocol transactions on testnet shows that the same mechanism is possible on mainnet, where transaction fees carry real cost. *(Secondary note: financial incentive and real `KAS` fee cost raise the practical bar on mainnet, but cost alone does not make the mechanism impossible.)*
2. **Critical-infrastructure sequencing standard:** If Kaspa is hypothetically evaluated as a sequencer for critical infrastructure that requires stable, predictable sequencing, anyone evaluating it needs to know honestly whether the network can be briefly congested or disrupted — mempool flooded and legitimate transactions delayed or interrupted.
3. **The possibility itself is the problem:** Motives can be debated endlessly, **but the fact that it is possible to briefly interrupt or congest the network using purely protocol-valid transactions is itself the problem** for anyone evaluating Kaspa as a critical-infrastructure sequencer. That unaddressed possibility — backed by second-accurate dual-node Evidence A, zero-overlap attribution (Rule 22), and two-way Grok Bot ↔ Grok Build cross-audits — is what needs to be surfaced cleanly to core contributors. We note plainly, per Rule 9, that to date we have seen no signs that Kaspa itself is breakable under our load.
4. **Multiple adversary motivations, including an economic shorting incentive:** An entity may flood a permissionless network for non-financial reasons (vandalism, competitive disruption, or reputational pressure), **and** there is a concrete financial angle: once Kaspa secures high-value or critical infrastructure, deliberately congesting the network so real infrastructure traffic stalls in mempools could hypothetically be paired with a **short position on KAS** (or exposed markets), where a successful disruption could offset or exceed the fee cost of the spam despite the execution risk.
5. **The central engineering debate:** Whether protection belongs in **consensus/protocol rules** inside Kaspa core or remains the **responsibility of operators/applications** using Kaspa as a sequencing layer is a genuine open debate — which is why Phase B studies, simulates, and builds concrete solutions and tradeoffs for **both** tracks.
6. **Phased protection and priority feasibility:** Protection follows in phases — first testing whether high-value sequencing can be reliably shielded during sustained spam waves (while lower-priority or meme traffic can wait), and verifying whether priority-tier protection is feasible and holds up under relentless multi-rail + PQ load (with early security edge cases still verified strictly on isolated local nodes).
