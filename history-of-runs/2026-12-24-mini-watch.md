> [tn-master](../README.md) · [history-of-runs](README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · Kaspa Testnet-10 only; tKAS has no value.

# Mini node watch, 24 Dec 2026

The Mini TN10 `kaspad v2.3.0` and its 7-thread miner. If either process is gone, the watch starts the same private pruned node again on the existing datadir, which is the resync, and starts the miner again. A full mempool is not repaired here. Each row is one move. No key, seed, transaction id, address, host, or port.

| Time (Brussels) | Move |
|---|---|
| 2026-12-24 09:18 | Watch armed. The node process from the 08:10:25 restart was up and accepting blocks, including blocks the miner had submitted. The 7-thread miner was hashing at about 5.5–6.2 MH/s. |
| 2026-12-24 19:19:45 | The 10-hour watch loop reached its time limit. The node and the 7-thread miner had stayed up since 08:10:25, so neither was restarted. The watch loop was started again. |
| 2026-12-25 05:19:50 | The 10-hour watch loop reached its time limit again. The node and the 7-thread miner had stayed up since 08:10:25 on 24 Dec, so neither was restarted. The watch loop was started again. |
| 2026-12-25 15:20:10 | The 10-hour watch loop reached its time limit again. The node and the 7-thread miner had stayed up since 08:10:25 on 24 Dec, so neither was restarted. The watch loop was started again. |
| 2026-12-25 16:07:00 | Stopped the Mini v2.3.0 node and its 7-thread miner on request. Disabled scheduled tasks stp-mini-counter-f1106, tn10-mini-prerun-2026-11-11, and tn10-mini-runner-2026-11-10. Stopped the watch so it would not start them again. |
