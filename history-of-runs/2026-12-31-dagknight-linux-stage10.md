# 2026-12-31 — Applied DAG Knight Study: Linux Stage 10 (Run 25)

> Experimental. [Disclaimer](../DISCLAIMER.md). Closed-lab study in [STP-KAS/kaspa-dagknight-study](https://github.com/STP-KAS/kaspa-dagknight-study) pinned to `kaspanet/rusty-kaspa@9e266408`. Not mainnet, not public TN14. Nothing posted upstream. Evidence A unless marked otherwise.

- **Pre-registration:** MC-17, commit `230eb48`, written before Stage 10 trials. Storm means average tips above 10. Laggy means average block-count lag above 100.
- **Run 25, 25 scored trials, 0 panics, 0 errors.** Report commit `b6849bd`. Docs commit `6b82c92`.
- **Split layout at 500 ms, 5 trials per engine.** Nodes on cores 0-1, 2-3 and 4-5; three miners and the proxy on cores 6-7. `nproc` = 8. DK storms 1 of 5. GD storms 0 of 5. Median split DK block rate 5.00 blocks/s. **H1 supported** at the boundary: one split DK trial still stormed.
- **Unpinned 500 ms, 5 trials per engine.** DK storms 2 of 5, laggy 4 of 5. Pinned DK was 5 of 5 storms and 4 of 5 laggy. **H2 refuted at 500 ms.** GD storms 0 of 5.
- **Unpinned 300 ms.** DK 3 trials: storms 2 of 3, laggy 2 of 3. Pinned DK was 2 of 5 storms and 0 of 5 laggy. **H2 neither supported nor refuted at 300 ms.** GD 2 scored trials, below the minimum of 3. A third GD trial was stopped unfinished at 17:28 Brussels.
- **H3 refuted** for lag above 100 before onset and for a large unorphan burst. Lag above 100 preceded onset in 11 of 12 DK storms, not in unpinned DK 500 ms trial 4.
- **Invalid merkle root:** observed again in unpinned trials, on the body-validation path `BadMerkleRoot`. Characterized as an observation, not a vulnerability claim. Cause not established.
- Desk and Mini were not used.


## Correction note (2027-01-01, 09:20 Brussels)

The delay-dependent DAG Knight backlog or storm results recorded here hold only for the star topology used by the earlier 3-node harness. In that harness, nodes 2 and 3 were started with `--connect`, which sets `inbound_limit = 0` (`kaspad/src/daemon.rs:566-568`), so the nodes formed a star centered on node 1, and the node 2 to node 3 pair had an effective delay of about twice the configured link delay. On the symmetric 3-cycle, Run 74b found no backlog at 500 ms: route-full rejects 0 in all 20 trials, onset 0/10 at 500 ms and 0/10 at 300 ms, and only CPU ms/block differed. See [stage11/asymmetric-star-root-cause.md](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/stage11/asymmetric-star-root-cause.md) (`53057ba`) and [Run 74b](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2027-01-01-run74b-stage11-sym-confirm.md) (`bcb7ba2`).

"Rule not met" means no storms were observed (0/10, exact 95% upper bound 30.8%), not no effect. Symmetric 500 ms DK still showed 2.2x the CPU, about 10x the steady-state lag (30.25 vs 3.00 blocks) and about 18x the settle time (12.1 vs 0.65 s). 74b changed two factors together (it removed the hub and halved the maximum pairwise delay), so Run 75 is what separates them.

## Follow-up correction (2027-01-01, 09:55 Brussels)

This dated follow-up narrows three sentences in the correction note above. The earlier text is left in place.

- The earlier delay-dependent DAG Knight backlog and storm results were obtained on the star topology (`--connect`, `inbound_limit = 0`), with an effective delay of about twice the link delay on the node 2 to node 3 pair. They were not reproduced at 500 ms per link on the symmetric 3-cycle (Run 74b). Run 75 shows that backlog also occurs on the symmetric 3-cycle at 1000 ms per link.
- In Run 74b, among the four pre-registered primary endpoints, only CPU ms/block differed (median 9.485 vs 4.32). Steady-state lag and settle time, which are not primary endpoints, also differed.
- Run 74b changed two factors together (it removed the hub and halved the maximum pairwise delay). Run 75 shows that a hub is not necessary for backlog at 1000 ms per link. Run 75 does not separate the two factors at 500 ms: it set all three links to 1000 ms, so its mean pairwise delay is about 1000 ms, against about 667 ms in the 500 ms star, and it had no GHOSTDAG arm. Run 75c is the pre-registered GHOSTDAG control at symmetric 1000 ms.

See [audits/grok-bot-cross-audit-run75.md](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/audits/grok-bot-cross-audit-run75.md) (`4c75368`).
