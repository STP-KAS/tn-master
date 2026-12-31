# 2026-12-31 — Applied DAG Knight Study: Linux Stage 9 (Run 24 tip-storm investigation)

> Experimental. [Disclaimer](../DISCLAIMER.md). Closed-lab study in [STP-KAS/kaspa-dagknight-study](https://github.com/STP-KAS/kaspa-dagknight-study) pinned to `kaspanet/rusty-kaspa@9e266408`. Not mainnet, not public TN14. Nothing posted upstream. Evidence A. Preliminary.

- **Run 24, 40 trials, 5-minute windows, 0 panics, 0 errors.** Study commit `52450da`.
- **150 ms, pinned versus unpinned, 5 trials per engine and arm:** pinned DK median CPU `6.71 ms/block`, pinned GD `2.68` (ratio of medians `2.50x`). 0 of 5 pinned DK trials had average block-count lag above 100. Unpinned DK median `92.13 ms/block`, 5 of 5 laggy. Unpinned GD median `4.17`, 2 of 5 laggy. No 150 ms trial reached average tips above 10.
- **Pinned 300 ms, 5 trials per engine:** DK storms in 2 of 5 trials. GD storms in 0 of 5.
- **Pinned 500 ms, 5 trials per engine:** DK storms in 5 of 5 trials (average tips 19.45–37.77). GD storms in 0 of 5, although pinned GD had average lag 236–295.
- **Reading:** shared-core contention is associated with the 150 ms DK lag regime, but it is not necessary for a DK tip storm, because storms occurred with dedicated cores. Each node shared two cores with its miner, and there was no unpinned control at 300 or 500 ms, so delay and the core cap are not separated.
- **Onset:** in the pinned storms checked, block-count lag above 100 appeared before or near the first tip count of 10 or more.
- **Method self-challenge:** recorded in `audits/method-challenge.md` section 9.
