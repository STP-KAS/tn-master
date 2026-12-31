> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Mini reading of getBlockDagInfo, Applied DAG Knight, 31 Dec 2026

**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.

No new mine. Not two machines. Not a rate. Recorded at 06:38:59 +01:00.

Public copy: [Mini getBlockDagInfo fields](https://github.com/STP-KAS/kaspa-dagknight-study/blob/main/mini/2026-12-31-daginfo-fields.md).

Pin `9e266408ab010890f31fb47a17571628010686e4`.

On this pin, `get_block_dag_info_call` fills `block_count`, `header_count`, and `virtual_daa_score` from one stats result, `tip_hashes` from a tips call, and `sink` from a sink call. Those calls are joined. Virtual parents are read after that join. The healed read at 06:36:45 had block counts 69, 47, and 69 and one sink string. On each process the virtual DAA equaled that process's block count. This page does not say the separate calls caused the 47.
