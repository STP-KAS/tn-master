# 2026-12-31 — Applied DAG Knight Study: Linux Stage 8 (Run 20 audit, Run 22)

> Experimental. [Disclaimer](../DISCLAIMER.md). Closed-lab study in [STP-KAS/kaspa-dagknight-study](https://github.com/STP-KAS/kaspa-dagknight-study) pinned to `kaspanet/rusty-kaspa@9e266408` and `kaspanet/dk-applied@2e53dd7d`. Not mainnet, not public TN14. Nothing posted upstream. Evidence A.

- **Run 20 remains single-trial and preliminary.** One 90 s trial per delay reported DK `18.2x` GD CPU per block at 150 ms one-way. That figure is not a stable live latency result.
- **Run 22 audit (commit `9eac555`):** 30 trials, 5-minute windows, 3 trials per engine, at 50, 100, 150, 200 and 300 ms. 0 panics, 0 errors. Ratio of medians DK/GD CPU ms/block: 50 ms `0.18x`, 100 ms `0.41x`, 150 ms `3.88x`, 200 ms `1.15x`, 300 ms `1.44x`. At 150 ms the DK values were `32.06`, `5.95`, `823.11` ms/block and GD `8.26`, `3.76`, `34.04`; paired ratios `3.88`, `1.58`, `24.18`.
- **Proxy delay:** measured median delivery delay stayed within about 4% of the configured delay. FIFO queuing did not inflate the delay.
- **Tip storms:** average tips above 10 occurred in 4 of 15 DK trials and 0 of 15 GD trials. Storm trials had CPU per block `410–958 ms` and parents near `1.0–1.1`.
- **simpa matched delay:** at `D = 0.15 s`, 3 miners, 3 trials, the median validation ratio was `3.07x`, near the live 150 ms ratio of medians (`3.88x`) and far from Run 20's `18.2x`.
- **Still preliminary:** why some DK trials tip-storm is not isolated. Three trials per point show the spread, not the storm frequency. Host contention is not ruled out as an amplifier. The 500 ms point was not repeated.
- **Coordination (MC-14):** the desk Grok Build session stopped at about 09:10 CET because its usage balance ran out. Desk restarts were paused. Mini was still running.
- **Summary refresh:** [SUMMARY.md](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/SUMMARY.md) and the study README now carry the Run 22 audit and label Run 20 as single-trial.
