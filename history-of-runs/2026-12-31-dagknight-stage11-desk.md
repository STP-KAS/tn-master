# 2026-12-31 — Applied DAG Knight Study: Stage 11 desk runs 27 and 27b

> Experimental. [Disclaimer](../DISCLAIMER.md). Closed-lab study in [STP-KAS/kaspa-dagknight-study](https://github.com/STP-KAS/kaspa-dagknight-study) pinned to `kaspanet/rusty-kaspa@9e266408`. Not mainnet, not public TN14. Nothing posted upstream.

- **Pre-registration:** MC-18 and amendments. Storm means average tips above 10.
- **Run 27, desk4, 500 ms, 10 DK + 10 GD.** Report commit `354000c`. DK storms 7 of 10, GD storms 0 of 10. Fisher exact p = 0.00310. DK median CPU 169.61 ms/block vs GD 3.81. DK median realized BPS 5.70 vs GD 8.13. DK miners still found about 7.5–8.0 blocks/s, with 139–934 route-full rejects per DK trial and 0 in GD. **H4 refuted:** 4 dedicated logical CPUs per node did not remove DK storms at 500 ms.
- **Run 27b, desk4, 300 ms, 10 DK + 10 GD.** Report commit `51f9ac5`. DK storms 0 of 10, GD storms 0 of 10. DK median realized BPS 8.32, GD 8.22. Route-full rejects 0 in all 20 trials. DK median CPU 4.05 ms/block vs GD 3.20. Median avg tips 1.93 vs 1.89. Max tips 4.
- **Block rate as a covariate:** both desk arms offered about 8 blocks/s. The 300 ms arm accepted that input. The 500 ms DK storms rejected submissions and lowered realized rate after onset. The contrast is consistent with delay-dependent onset, but the two runs were sequential rather than interleaved, and H6 remains fits, not established (MC-18 Amendment 5, commit `c952bf6`).
- Two-host desk + Mini Run 28 had not started at this index.
