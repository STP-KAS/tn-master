"""Write the study reports from the same functions the tests call."""

from __future__ import annotations

import json
from pathlib import Path

from drafts_exec.fee_market import (
    PRICE_PATHS,
    evaluate_octave,
    first_short_octave,
    multi_rail,
    naming_scale_table,
    one_rail,
    spike_then_nothing,
    standard_rows,
    zero_fees,
)
from drafts_exec.hardware import maker_count, mined_coin_conversion, scorecard
from drafts_exec.intendo import (
    Intendo,
    canonical_subset_document,
    dac_payoff,
    largest_headcount_subset,
    manipulation_window_seconds,
    multiplex,
    Market,
)
from drafts_exec.ksd import (
    ORACLE_SOURCE_NOTE,
    buffer_truth_table,
    crash_crossings,
    crossings_along_path,
    default_cohort,
    drop_to_ratio,
    freshly_mined_slice,
    MINT_RATIO,
    LIQUIDATION_RATIO,
    PAR_RATIO,
    oracle_lag_hours,
)
from drafts_exec.payload import PAYLOAD_LEN, build_payload, KINDS
from drafts_exec.subsidy import PRE_DEFLATIONARY_KAS_PER_SEC, subsidy_kas_per_sec
from drafts_exec.superapp import CHANNELS, FIRST_CHAIN_JOB, FIRST_LOCAL_JOB

BANNER = """> **Experimental. We are just trying this.**
>
> A number here is a scenario or a testnet measurement, labeled as which. It is not a price, not a fee to copy, and not a claim about Kaspa core or about Project Staghunt or Kaspa Dollar shipping anything. tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../../DISCLAIMER.md)
"""

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
OFFCHAIN = ROOT / "offchain"


def classroom_agents() -> list[Intendo]:
    return [
        Intendo("assistant", 2, 10),
        Intendo("visitor", 2, 4),
        Intendo("prof", 3, 10),
        Intendo("alone", 5, 10),
    ]


def _n(value: float, digits: int = 4) -> str:
    if value is None:
        return ""
    text = f"{value:.{digits}f}"
    if "." in text:
        # Only trim zeros after a decimal point. Plain rstrip("0") also ate the
        # trailing zeros of integers (38016000 became 38016, 3500 W became 35 W).
        text = text.rstrip("0").rstrip(".")
    return text if text else "0"


def write_fee(path: Path) -> None:
    flat = PRICE_PATHS[0]
    rows = standard_rows(user_tx_per_sec=50)
    short = first_short_octave(flat, zero_fees())
    short_multi = first_short_octave(flat, multi_rail())
    gap = evaluate_octave(short, flat, zero_fees())
    spike = spike_then_nothing()
    scale = naming_scale_table()
    lines = [
        "# Draft 01 — fee-market scenarios",
        "",
        BANNER,
        "",
        "Run by local Grok Build on the desktop. Certainty **A** for the subsidy halving arithmetic (public consensus formula). Certainty **C** for every price index, cost fraction, and fee split. Nothing here was read from mainnet.",
        "",
        f"Pre-deflationary subsidy in the consensus constants: {PRE_DEFLATIONARY_KAS_PER_SEC} KAS/s. Deflationary month 0: {subsidy_kas_per_sec(0)} KAS/s. This page does not pin that schedule to a calendar month.",
        "",
        "## Assumption",
        "",
        "Cost fiat per second stays at half of month-0 subsidy fiat at price index 1. That is 220 in the same units. It is a knob, not a power bill we measured.",
        "",
        f"Under that knob, a flat price index, and zero fees, the first short octave is **{short}**. Subsidy there is {gap.subsidy_kas_per_sec} KAS/s. The fee gap is **{_n(gap.fee_kas_gap_per_sec)} KAS/s**.",
        "",
        f"A modest multi-rail split of 0.05 KAS/s on each of seven rails (0.35 KAS/s together) does not move that octave. First short octave stays **{short_multi}**. Ordinary small fees are not the security budget while the subsidy is still in the hundreds of KAS per second. They become the budget only in later octaves, and only if they are still there.",
        "",
        "User fee in the table divides the whole fee flow by an assumed 50 tx/s. That is an average under the assumption, not a posted fee.",
        "",
        "## Octave rows",
        "",
        "| Path | Fees | Octave | Subsidy KAS/s | Price index | Subsidy fiat/s | Fee KAS/s | Fee share | Covers cost | Fee KAS/s gap | User fee KAS/tx | Plan |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        lines.append(
            "| {price} | {fees} | {oct} | {sub} | {px} | {sf} | {fk} | {share} | {cov} | {gap} | {user} | {plan} |".format(
                price=row.price_path,
                fees=row.fee_split,
                oct=row.octave,
                sub=_n(row.subsidy_kas_per_sec),
                px=_n(row.price_index),
                sf=_n(row.subsidy_fiat_per_sec),
                fk=_n(row.fee_kas_per_sec),
                share=_n(row.fee_share_of_pay),
                cov="yes" if row.covers_cost else "no",
                gap=_n(row.fee_kas_gap_per_sec),
                user=_n(row.user_fee_kas_per_tx) if row.user_fee_kas_per_tx is not None else "",
                plan="yes" if row.plan else "no",
            )
        )
    lines += [
        "",
        "## Refused as a plan",
        "",
        f"One rail (`{one_rail().name}`) puts the whole 0.35 KAS/s on naming. `plan` is no.",
        "",
        f"Spike (`{spike.name}`) is {spike.total_kas_per_sec()} KAS/s for a single month in the residual bucket, then nothing. It is not next month's power bill. `plan` is no.",
        "",
        "The up path doubles the price index every octave and uses zero fees. Subsidy fiat stays 440. Fee share stays 0. The path covers the cost knob and still builds no fee habit.",
        "",
        "## Naming sum, as a stock",
        "",
        "K's public claim of over 37,000 KAS sent to miners is a cumulative sum, not a rate. Share of one day of subsidy at each octave:",
        "",
        "| Octave | Subsidy KAS/day | 37,000 as a share of that day |",
        "| --- | --- | --- |",
    ]
    for row in scale:
        lines.append(
            f"| {row['octave']} | {_n(row['subsidy_kas_per_day'], 0)} | {_n(row['cumulative_as_share_of_one_day'], 6)} |"
        )
    lines += [
        "",
        "Seed for this run: `20261227`. Cost fraction: `0.5`. User tx/s assumption: `50`.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_ksd(path: Path) -> None:
    spec = default_cohort()
    waves = crossings_along_path(spec)
    crash = crash_crossings(spec.entry_prices, 2.2, 0.70)
    fresh = oracle_lag_hours(1.0, (0.60,))
    marked = oracle_lag_hours(1.0, (0.50, 0.50, 0.50, 0.50, 0.50), start_stored=2.0)
    waiting = sum(1 for row in marked if row["liquidation_waiting_on_oracle"])
    lines = [
        "# Draft 04 — vault arithmetic, buffer table, cohort sketch",
        "",
        BANNER,
        "",
        "Classroom arithmetic on the preliminary 250% / 200% / 100% ratios. Not Kaspa Dollar. Not their covenant. Not a launch-date recommendation.",
        "",
        f"From a fresh mint at {MINT_RATIO}, the price drop to the {LIQUIDATION_RATIO} line is **{_n(drop_to_ratio(MINT_RATIO, LIQUIDATION_RATIO), 2)}** (20%). The drop to par backing at {PAR_RATIO}, if nobody liquidates, is **{_n(drop_to_ratio(MINT_RATIO, PAR_RATIO), 2)}** (60%).",
        "",
        "At the line (price factor 0.80) liquidation has not opened. Just under it (0.79) a fair restore, with no penalty assumed, repays a small share of the debt and returns the vault to 200%. Their pages may include a penalty. We did not code one.",
        "",
        "At par (price factor 0.40) a fair exchange that repays the debt consumes the collateral. There is no remaining 200% vault. Below par, the same sentence holds and the KSD is unbacked if nobody already liquidated.",
        "",
        "A vault minted at 250% and then marked up by a doubling sits at 500%. The drop from that new price back to 200% is 60%. The cohort that minted at the high is the fragile one. The cohort that minted and then watched the price rise is not the same row.",
        "",
        "## Freshly mined coin",
        "",
        "Hold keeps the coin. Sell spends the upside. Mint-at-minimum locks the coin and mints `1 / 2.5` KSD per unit of price. The slice below is that third choice.",
        "",
        "```json",
        json.dumps(freshly_mined_slice(0.79), indent=2),
        "```",
        "",
        "## Buffer truth table",
        "",
        "A second pile of KAS does not raise this vault's ratio unless a spend rule touches this vault's debt or collateral.",
        "",
        "| Rule | Vault ratio changes | Helps this vault as specified | Freeze-switch risk |",
        "| --- | --- | --- | --- |",
    ]
    for row in buffer_truth_table():
        lines.append(
            f"| {row['rule']} | {str(row['single_vault_ratio_changes']).lower()} | {str(row['helps_a_vault']).lower()} | {str(row['freeze_switch_risk']).lower()} |"
        )
    lines += [
        "",
        "The cannot-spend row helps no vault. The admin-key row helps and is a freeze switch. The two covenant rows, as specified here, do not by themselves change one vault's ratio. A design that wants them to must say which vault's debt or collateral moves.",
        "",
        "## Cohort",
        "",
        f"Seed `{spec.seed}`. 80 vaults entered at 1.0, 80 at 1.2, 80 at 2.0. Spot path {list(spec.spot_path)}. Counts are first prints under 200%.",
        "",
        "| Step | Spot | Newly under 200% | Fair restore works | Already under par |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in waves:
        lines.append(
            f"| {row['step']} | {row['spot']} | {row['newly_below_liquidation']} | {row['of_which_fair_restore_works']} | {row['of_which_already_under_par']} |"
        )
    lines += [
        "",
        f"The grind crosses in three waves of 80. One update from 2.2 to 0.70 crosses **{crash['crossed_on_this_update']}** vaults together, of which **{crash['crossed_and_already_under_par']}** are already under par so a fair restore cannot rebuild a 200% vault. What liquidators do with seized KAS is not in this model. The model only counts the crossings.",
        "",
        "## Oracle lag",
        "",
        ORACLE_SOURCE_NOTE,
        "",
        "From a fresh mint, the 20% cushion is narrower than the recorded 25% hourly bound. One hour in which spot falls through the line also walks the stored price through the line. Waiting does not show up. After a markup from 1 to 2, a crash of spot to 0.5 leaves liquidation waiting on the stored price for "
        f"**{waiting}** hour(s) in the five-hour sketch before the stored price itself is under the line.",
        "",
        f"Fresh-mint hour-1 stored price in the 0.60 spot sketch: {fresh[0]['stored']}.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_hardware(path: Path) -> None:
    rows = scorecard()
    lines = [
        "# Draft 03 — cited hash-per-watt and the mined-coin slice",
        "",
        BANNER,
        "",
        "Track A figures are aggregator listings read on 27 Dec 2026. They are not a wall-meter reading and not a vendor PDF this desk opened. Track B (FPGA, home-built ASIC) is unmeasured. No mainnet mining. No profit column, on purpose.",
        "",
        f"Cited rows with both a hash figure and a watt figure come from **{maker_count()}** makers in this table. That is not a hashrate-share census. We still have not counted how much network hash sits in the top one or two vendors.",
        "",
        "Pool score is `best cited joules per terahash / this row`. 1.0 matches the best listing in this table. Sovereignty is a different score: 1 means a person buys a finished unit, 2 means the goal is open parts. A high sovereignty score with an empty pool score is an unmeasured hope.",
        "",
        "| Model | Maker | TH/s | Watts | J/TH | Pool score | Sovereignty | Sources |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        lines.append(
            "| {model} | {maker} | {th} | {w} | {j} | {pool} | {sov} | {n} |".format(
                model=row["model"],
                maker=row["maker"],
                th="" if row["hashrate_th_s"] is None else _n(row["hashrate_th_s"], 1),
                w="" if row["watts"] is None else _n(row["watts"], 0),
                j="" if row["joules_per_th"] is None else _n(row["joules_per_th"], 2),
                pool="" if row["pool_score_vs_best_cited"] is None else _n(row["pool_score_vs_best_cited"], 3),
                sov="" if row["sovereignty"] is None else row["sovereignty"],
                n=row["source_count"],
            )
        )
    lines += [
        "",
        "Sources, as used: Kryptex device page for the IceRiver KS7 (page said updated 26 Dec 2026); asicprofit listing for the same model; projecthash comparison table; a 14 Dec 2026 secondary article naming the same Bitmain and IceRiver figures. Single-source rows are marked by source count 1.",
        "",
        "The mined-coin conversion uses the Draft 04 classroom rules. Just under the liquidation line:",
        "",
        "```json",
        json.dumps(mined_coin_conversion()["mint_minimum_then_hold_through"]["just_under_the_line"], indent=2),
        "```",
        "",
        "A freshly mined coin and an old underwater bag are different cost bases. This table does not know anyone's cost basis. Draft 06 keeps that point.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_intendo(path: Path, hunt_document: dict) -> None:
    agents = classroom_agents()
    chosen = largest_headcount_subset(agents)
    funded = dac_payoff(benefit=10, show_up_cost=3, fail_reward=3, funded=True)
    unfunded = dac_payoff(benefit=10, show_up_cost=3, fail_reward=3, funded=False)
    shared = (Intendo("a", 2, 10), Intendo("b", 2, 10))
    mux = multiplex(
        [Market("pool", shared, "headcount"), Market("exit", shared, "headcount")],
        shared_capital=20,
        order=["pool", "exit"],
    )
    lines = [
        "# Draft 06 — monotone intendo sketch",
        "",
        BANNER,
        "",
        "This is our reading of the monotone subset question in the April 2026 six-pager. It is not his software. Threshold FHE, designated-verifier proofs, and a hidden pack are not in this repository. Non-monotone intendos raise, and the tests check that they raise.",
        "",
        "Classroom hunt, headcount mode. Thresholds differ on purpose (his professor example, scaled down).",
        "",
        "| Agent | Threshold | Capital | In the largest subset |",
        "| --- | --- | --- | --- |",
    ]
    chosen_ids = {item.agent_id for item in chosen}
    for agent in agents:
        lines.append(
            f"| {agent.agent_id} | {agent.threshold} | {agent.capital} | {'yes' if agent.agent_id in chosen_ids else 'no'} |"
        )
    lines += [
        "",
        f"Largest subset size: **{len(chosen)}**. `alone` (threshold 5) stays out. The public document that the TN14 payload hashes is `offchain/hunt-subset.json`.",
        "",
        "## Capital multiplexing",
        "",
        f"Two markets, same two intendos, shared capital 20. Order is pool then exit. Pool fired: {mux[0].fired}, capital used {mux[0].capital_used}. Exit fired: {mux[1].fired}. The first hunt spent the capital.",
        "",
        "## DAC sketch",
        "",
        "Numbers are an assumption (benefit 10, show-up cost 3, fail reward 3), not his parameters.",
        "",
        f"- Funded: {funded['label']}. Fail payoff {funded['payoff_if_hunt_fails']}.",
        f"- Unfunded: {unfunded['label']}. Fail payoff {unfunded['payoff_if_hunt_fails']}.",
        "",
        "## Real-time window, as arithmetic",
        "",
        f"At 10 blocks per second, one block of wait is {manipulation_window_seconds(1)} seconds. That is the public block interval, not an inclusion measurement, and not a deployment of Project Staghunt. The TN14 report replaces this figure with the wall-clock time of one 38-byte hunt payload, on testnet, for this tooling.",
        "",
        "The qualifying subset document:",
        "",
        "```json",
        json.dumps(hunt_document, indent=2),
        "```",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_names_and_superapp(path: Path) -> None:
    lines = [
        "# Drafts 02 and 05 — records, names, and the app split",
        "",
        BANNER,
        "",
        "## What partly sequenced means here",
        "",
        f"On chain: a {PAYLOAD_LEN}-byte payload. Magic, version, kind, and a 32-byte hash. Off chain: the document. Kinds: {', '.join(f'{k}={v}' for k, v in KINDS.items())}.",
        "",
        "The payload does not contain the document. A second person hashes the document and compares. Tests check that the document bytes are not a substring of the payload.",
        "",
        "Pruning: the payload sits in the block. After the node prunes that block, this hash is not in the UTXO set. The prototype verifies while the node still returns the block. It does not make the record survive pruning. That open question stays open.",
        "",
        "## Three name systems",
        "",
        "We did not buy a name and we did not query their contracts. The table is the draft's reading of their public pages.",
        "",
        "| System | Term | Fee destination, as they tell it | Covenant, as they tell it | Our check |",
        "| --- | --- | --- | --- | --- |",
        "| KNS `.kas` | Their migration is in motion | Not shown to us | Moving onto covenants on testnet | Not run |",
        "| K username | Rent, one to two years | They say miners receive all of it, and over 37,000 KAS so far | Covenant gifting in their 5.5 notes | Not audited |",
        "| dotk `.k` | Until the holder releases it. No rent in that design | Not shown to us | They describe a mainnet covenant, live 13 Sep 2026 | Not bought |",
        "",
        "A classroom name anchor in `offchain/name-anchor.json` is none of these three. The TN14 transaction hashes that file. It does not register a `.kas`, a K username, or a `.k` name.",
        "",
        "## Super-app",
        "",
        f"First job that must work with no chain: **{FIRST_LOCAL_JOB}**. First chain job: **{FIRST_CHAIN_JOB}**. The feature list is the analogy. The control structure we are refusing is a vendor or a model that can spend.",
        "",
        "The local agent can draft, summarize, explain a fee, and prepare a payment. It has no spend key. `confirm_and_send` refuses unless the person passes confirmation. The chain port refuses a document that contains a message body.",
        "",
        "| Channel | What the person can do | What we give up | Strict build |",
        "| --- | --- | --- | --- |",
    ]
    for row in CHANNELS:
        lines.append(
            f"| {row['channel']} | {row['person_can']} | {row['given_up']} | {'yes' if row['strict_build'] else 'no'} |"
        )
    lines += [
        "",
        "Ubuntu is the strict build on paper. This session ran the library on the desktop's Windows host. That is the second channel, not a store submission. No notarization check was performed. No phone build.",
        "",
        "AI chores implemented: draft a reply, summarize a thread, explain a fee, prepare a payment. Failure mode for each: the draft can be wrong, and the payment cannot leave without the person. A model that holds a seed is out.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_offchain(hunt_document: dict) -> None:
    OFFCHAIN.mkdir(parents=True, exist_ok=True)
    (OFFCHAIN / "commitment-blob.txt").write_text(
        "This file is the bulk. The chain record is only its hash.\n",
        encoding="utf-8",
        newline="\r\n",
    )
    (OFFCHAIN / "name-anchor.json").write_text(
        json.dumps(
            {
                "v": 1,
                "system": "classroom",
                "label": "desk.draft02",
                "note": "not KNS, not K, not dotk",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
        newline="\r\n",
    )
    (OFFCHAIN / "hunt-subset.json").write_text(
        json.dumps(hunt_document, indent=2) + "\n",
        encoding="utf-8",
        newline="\r\n",
    )
    intent = {
        "v": 1,
        "to_label": "classroom-payee",
        "amount_sompi": 10_000_000,
        "purpose": "draft05-confirmed-payment",
    }
    (OFFCHAIN / "payment-intent.json").write_text(json.dumps(intent, indent=2) + "\n", encoding="utf-8", newline="\r\n")
    # Touch the builders so a drift in payload length fails this script.
    for kind, name in (
        (1, "commitment-blob.txt"),
        (2, "name-anchor.json"),
        (3, "hunt-subset.json"),
        (4, "payment-intent.json"),
    ):
        payload = build_payload(kind, (OFFCHAIN / name).read_bytes())
        if len(payload) != PAYLOAD_LEN:
            raise RuntimeError(name)


def main() -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    chosen = largest_headcount_subset(classroom_agents())
    hunt_document = canonical_subset_document(chosen, "headcount")
    write_offchain(hunt_document)
    write_fee(RESULTS / "01-fee-market.md")
    write_ksd(RESULTS / "04-ksd-vault.md")
    write_hardware(RESULTS / "03-hardware.md")
    write_intendo(RESULTS / "06-intendo.md", hunt_document)
    write_names_and_superapp(RESULTS / "02-and-05-records.md")
    print("wrote", RESULTS)


if __name__ == "__main__":
    main()
