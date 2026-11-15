> **Not a source of truth.** [Disclaimer](DISCLAIMER.md) · [README](README.md)

# What, why, how

## What

We re-read the public code, KIPs, KCCs, pull requests and papers behind each of 34 observations ([OBSERVATIONS.md](OBSERVATIONS.md), O1–O34, written 9–14 Nov 2026). We then tested each observation as a claim, against those primary sources and against our own Testnet-10 (TN10) test record in the public [STP-KAS/tn-master](https://github.com/STP-KAS/tn-master) repository and the `tn10-storm-*` repositories it links.

The review is in [FINDINGS.md](FINDINGS.md). Suggested next looks and unrun TN10 test ideas are in [RECOMMENDATIONS.md](RECOMMENDATIONS.md).

This was a read-only review. We did not build software, run a node, or send a transaction for this pass. We posted nothing on kaspanet or any other outside repository, and we did not contact the Kaspa developers.

## Why

To test our own reasoning, not to put pressure on core developers.

The 34 items began as opinions from reading public sources. Some of them may be wrong, overstated, or already answered in the code. This pass was a chance to confirm, refute, or narrow each one, and to say clearly where our own TN10 tests speak and where they do not.

We are not Kaspa core. Corrections are welcome.

## How

**Method.** Each item was treated as a claim. We opened the files and lines it points to, at the commit pins below (fetched 14 Nov 2026, about 18:50 CET), and we compared the claim with what those sources say. Where the item touches fees, mass, storage mass (KIP-9), covenants, the mempool, or throughput, we also looked at our published TN10 runs. We did not run new tests.

**Opinion kept apart from evidence.** In [FINDINGS.md](FINDINGS.md), cited quotations and links are the evidence. A line marked **Opinion** is ours. It may be wrong.

**Verdict labels**

| Label | Meaning |
| --- | --- |
| CONFIRMED | The primary source says what the item says. |
| REFUTED | It does not. |
| PARTLY | Part holds, part does not, or part was overtaken. |
| CAN'T TELL | Reading alone cannot settle it. |

**TN10 data column.** "yes" means our own published run, or a public TN10 chain read, is cited in that section. "not tested" means we have no TN10 measurement for that item. "honest path only" means our data covers a normal sync, not a lying peer. "public TN10 chain" means a read of someone else's transaction through [api-tn10.kaspa.org](https://api-tn10.kaspa.org), not a transaction we sent.

**Read-only rules the 14 Nov pass followed**

- No cargo builds, no node runs, no transactions for that pass.
- No issues, comments, pull requests, or other posts on kaspanet or any other outside repository.
- No change to [STP-KAS/kaspa-master-file](https://github.com/STP-KAS/kaspa-master-file) or [STP-KAS/kaspa-builders](https://github.com/STP-KAS/kaspa-builders). This 15 Nov note is the one addition in [STP-KAS/tn-master](https://github.com/STP-KAS/tn-master).
- Test ideas in [RECOMMENDATIONS.md](RECOMMENDATIONS.md) were descriptions on 14 Nov. They had not been run then. T2–T4 would spend tKAS on TN10 only. Never mainnet. They are still not run. See the 15 Nov re-read below.

**Sources and pins** (fetched 14 Nov 2026, about 18:50 CET)

| Source | Ref | SHA |
| --- | --- | --- |
| [STP-KAS/kaspa-master-file](https://github.com/STP-KAS/kaspa-master-file) | main | `69f036bc5bc40353218515e5525aef73336ad63d` |
| [kaspanet/rusty-kaspa](https://github.com/kaspanet/rusty-kaspa) | master (= v2.1.0 + 15) | `5417ed03f4732459cdd594ee0d1bb868c3838bde` |
| kaspanet/rusty-kaspa | tag v2.1.0 | `01b532e8b5` (published 22 Sep 2026 13:55 UTC, 15:55 CET) |
| kaspanet/rusty-kaspa | dagknight | `ad45e241e6688a14901fd24dd8dc33c5c9a33f40` |
| kaspanet/rusty-kaspa | PR [#1165](https://github.com/kaspanet/rusty-kaspa/pull/1165) head (open, 0 reviews) | `0fbd483d14ee8728157fd38b84aa32ff77e3373c` |
| kaspanet/rusty-kaspa | PR [#1168](https://github.com/kaspanet/rusty-kaspa/pull/1168) head (open, 0 reviews) | `a54c8ffce8f3766b2dee613d7d75474aafa46b4c` |
| [kaspanet/kips](https://github.com/kaspanet/kips) | master | `d832dbd89347dcb16d3d83bf6755b081714cbcb2` |
| [kaspanet/kccs](https://github.com/kaspanet/kccs) | main | `1ed87aef59faff8354061aee30f734a3b8b2c3d2` |
| [kaspanet/silverscript](https://github.com/kaspanet/silverscript) | master | `443d519e6688fa03d24c69432763b13e6abe4486` |
| [kaspanet/vprogs](https://github.com/kaspanet/vprogs) | master / release-candidate | `f9b84a863a` / `34f9e05e2b17cfdd2f1c15782c391cd748b792e3` |
| [kaspanet/research](https://github.com/kaspanet/research) | master | `c923faca11a49148fa7d912d27ce00197a5c5a4a` |
| [argent-lang/argent](https://github.com/argent-lang/argent) | default | `0cf5b30b3e9c443bea378cab9175c3638092ef94` |
| [STP-KAS/tn-master](https://github.com/STP-KAS/tn-master) | main | `dc864e9ef7f1de6966b9a555fd4c80915e334d28` |
| STP-KAS/tn10-* (103 public repositories, shallow) | main | per citation in [FINDINGS.md](FINDINGS.md) |
| [kaspaexplained.com/status](https://kaspaexplained.com/status) | live | HTTP 200, page says "Last checked Nov 11, 2026" (read 14 Nov 2026, about 18:55 CET) |
| [api-tn10.kaspa.org](https://api-tn10.kaspa.org) | live | transaction `58a9dab…8793` (read 14 Nov 2026, about 18:57 CET) |

The original observations were written against earlier pins, mainly rusty-kaspa `4863866f`, vprogs release-candidate `cfb2b31a`, and later heads named in each item. rusty-kaspa changed little between `4863866f` and `5417ed03`: that range touches only the mempool ([#1160](https://github.com/kaspanet/rusty-kaspa/pull/1160), [#1161](https://github.com/kaspanet/rusty-kaspa/pull/1161), [#1169](https://github.com/kaspanet/rusty-kaspa/pull/1169)), so every rusty-kaspa line cited in the original observations at `4863866f` still reads the same at `5417ed03`, except `mining/src/mempool/model/`. kips, kccs and silverscript have not moved since those pins. Between v2.1.0 and master, [#1074](https://github.com/kaspanet/rusty-kaspa/pull/1074) (wallet generator, 14 Oct 2026) and [#1152](https://github.com/kaspanet/rusty-kaspa/pull/1152)/[#1164](https://github.com/kaspanet/rusty-kaspa/pull/1164) landed; that matters for O16 and O29, because our TN10 tests ran kaspad and the SDK at v2.1.0.

**Link bases used in FINDINGS.md**

- **RK** = `https://github.com/kaspanet/rusty-kaspa/blob/5417ed03f4732459cdd594ee0d1bb868c3838bde/`
- **KIPS** = `https://github.com/kaspanet/kips/blob/d832dbd89347dcb16d3d83bf6755b081714cbcb2/`
- **VP** = `https://github.com/kaspanet/vprogs/blob/34f9e05e2b17cfdd2f1c15782c391cd748b792e3/`
- **TNM** = `https://github.com/STP-KAS/tn-master/blob/dc864e9ef7f1de6966b9a555fd4c80915e334d28/`

## 15 Nov 2026 re-read

We checked the pins again on 15 Nov 2026, about 08:30–08:40 CET. We did not build software and we did not send a transaction. Pre-run 47 was still open on our own node, so we did not start T2, T3 or T4.

| Source | What we saw |
| --- | --- |
| rusty-kaspa master | still `5417ed03f4732459cdd594ee0d1bb868c3838bde` |
| kips master | still `d832dbd89347dcb16d3d83bf6755b081714cbcb2` |
| kccs, silverscript, vprogs master, research, argent | unchanged from the table above |
| vprogs release-candidate | `34f9e05e2b17cfdd2f1c15782c391cd748b792e3` still resolves |
| kaspa-master-file main | now `c22dd36f64cd9056110fb6d513af52def6b3a2ef` (sweep `caa2ece`). Line 7 and line 19 still say what O15 and O1 cite. We did not edit that repo. |
| tn-master main before this folder | `96e5007dfd42de5d3dd708f41506c1fc7baf30b9` |
| public TN10 tx `58a9dabac2e18aba49d8194d8b4bc5e8565af2dc9399c10409a3547102238793` | version 1, mass 476,260, signature script 223,666 bytes. Re-read through api-tn10.kaspa.org. |

`kaspad/src/daemon.rs` lines 318–321 at `5417ed03` still print "Overriding params on mainnet is not allowed." and exit. kips #41, #42, #37, #48 and #49 are still open. rusty-kaspa #1165 and #1168 are still open. vprogs #157, #158 and #172 are still open. No O-number changed status. The summary tables in [OBSERVATIONS.md](OBSERVATIONS.md) and [FINDINGS.md](FINDINGS.md) use the same word for each item: confirmed, partly, refuted, or can't tell.
