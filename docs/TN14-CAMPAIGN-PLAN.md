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
4. **Post-Stage-9 public write-ups** — update [`ADVICE-TO-DEVELOPERS.md`](../ADVICE-TO-DEVELOPERS.md) and publish our evidence-backed PQAI / testnet-to-mainnet advice for Kaspa core contributors (strictly sanitized, with zero unpatched private security details).
5. **Chapter 2: Isolated local security verification** — run stock-vs-patched scale tests on isolated local nodes only, under our full heavy-congestion multi-rail + PQ profile; complete two-way Grok Bot ↔ Grok Build cross-audits; and stage any responsible-disclosure drafts for operator review before anything is posted. This work stays strictly off public repos and live networks (Rules 14–15). Any new security finding or track that surfaces along the way is handled the same cautious way.
6. **Morning brief & steady-state readiness** — keep all three TN14 nodes and wallets warm and funded (Rule 19), monitor open upstream GitHub threads, and leave a concise brief for the next campaign.

## Why We Are Testing This (and What We Add)

1. **If it is provable on testnet with protocol-valid transactions, it is possible on mainnet:** Sustaining heavy congestion using only valid protocol transactions on testnet shows that the same mechanism is possible on mainnet, where transaction fees carry real cost. *(Secondary note: financial incentive and real `KAS` fee cost raise the practical bar on mainnet, but cost alone does not make the mechanism impossible.)*
2. **Critical-infrastructure sequencing standard:** If Kaspa is hypothetically evaluated as a sequencer for critical infrastructure that requires stable, predictable sequencing, anyone evaluating it needs to know honestly whether the network can be briefly digested — mempool flooded and legitimate transactions delayed or interrupted.
3. **Surfacing the unaddressed possibility for core contributors:** That unaddressed possibility — backed by second-accurate dual-node Evidence A, zero-overlap attribution (Rule 22), and two-way Grok Bot ↔ Grok Build cross-audits — is itself what needs to be surfaced cleanly to core contributors (while noting plainly, per Rule 9, that to date we have seen no signs that Kaspa itself is breakable under our load).
4. **Phased protection and priority feasibility:** Protection follows in phases — first testing whether high-value sequencing can be reliably shielded during sustained spam waves (while lower-priority or meme traffic can wait), and verifying whether priority-tier protection is feasible and holds up under relentless multi-rail + PQ load (with early security edge cases still verified strictly on isolated local nodes).
