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
