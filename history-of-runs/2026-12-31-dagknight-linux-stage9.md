# 2026-12-31 — Applied DAG Knight Study: Linux Stage 9 (Run 24 tip-storm investigation)

> Experimental. [Disclaimer](../DISCLAIMER.md). Closed-lab study in [STP-KAS/kaspa-dagknight-study](https://github.com/STP-KAS/kaspa-dagknight-study) pinned to `kaspanet/rusty-kaspa@9e266408`. Not mainnet, not public TN14. Nothing posted upstream. Evidence A. Preliminary.

- **Run 24, 40 trials, 5-minute windows, 0 panics, 0 errors.** Study commit `52450da`.
- **150 ms, pinned versus unpinned, 5 trials per engine and arm:** pinned DK median CPU `6.71 ms/block`, pinned GD `2.68` (ratio of medians `2.50x`). 0 of 5 pinned DK trials had average block-count lag above 100. Unpinned DK median `92.13 ms/block`, 5 of 5 laggy. Unpinned GD median `4.17`, 2 of 5 laggy. No 150 ms trial reached average tips above 10.
- **Pinned 300 ms, 5 trials per engine:** DK storms in 2 of 5 trials. GD storms in 0 of 5.
- **Pinned 500 ms, 5 trials per engine:** DK storms in 5 of 5 trials (average tips 19.45–37.77). GD storms in 0 of 5, although pinned GD had average lag 236–295.
- **Reading:** shared-core contention is associated with the 150 ms DK lag regime, but it is not necessary for a DK tip storm, because storms occurred with dedicated cores. Each node shared two cores with its miner, and there was no unpinned control at 300 or 500 ms, so delay and the core cap are not separated.
- **Onset:** in the pinned storms checked, block-count lag above 100 appeared before or near the first tip count of 10 or more.
- **Method self-challenge:** recorded in `audits/method-challenge.md` section 9.


## Correction note (2027-01-01, 09:20 Brussels)

The delay-dependent DAG Knight backlog or storm results recorded here hold only for the star topology used by the earlier 3-node harness. In that harness, nodes 2 and 3 were started with `--connect`, which sets `inbound_limit = 0` (`kaspad/src/daemon.rs:566-568`), so the nodes formed a star centered on node 1, and the node 2 to node 3 pair had an effective delay of about twice the configured link delay. On the symmetric 3-cycle, Run 74b found no backlog at 500 ms: route-full rejects 0 in all 20 trials, onset 0/10 at 500 ms and 0/10 at 300 ms, and only CPU ms/block differed. See [stage11/asymmetric-star-root-cause.md](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/stage11/asymmetric-star-root-cause.md) (`53057ba`) and [Run 74b](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/runs/2027-01-01-run74b-stage11-sym-confirm.md) (`bcb7ba2`).

"Rule not met" means no storms were observed (0/10, exact 95% upper bound 30.8%), not no effect. Symmetric 500 ms DK still showed 2.2x the CPU, about 10x the steady-state lag (30.25 vs 3.00 blocks) and about 18x the settle time (12.1 vs 0.65 s). 74b changed two factors together (it removed the hub and halved the maximum pairwise delay), so Run 75 is what separates them.
