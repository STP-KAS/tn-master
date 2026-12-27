"""Draft 03 scorecard. Cited listing figures, not a wall-meter reading.

No prices, no profit, no mainnet hash. Two scores stay separate:

- sovereignty: can a person obtain the machine without a vendor's permission?
- pool: cited joules per terahash, relative to the best cited figure in this table.

Unmeasured rows stay unmeasured.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

from drafts_exec.ksd import freshly_mined_slice


@dataclass(frozen=True)
class CitedMachine:
    model: str
    maker: str
    algorithm: str
    hashrate_th_s: float | None
    watts: float | None
    source: str
    source_date: str
    source_count: int
    # 2 = open parts, no miner vendor. 1 = finished unit a person can buy.
    # None = not scored.
    sovereignty: int | None
    note: str

    def joules_per_th(self) -> float | None:
        if self.hashrate_th_s is None or self.watts is None or self.hashrate_th_s <= 0:
            return None
        return self.watts / self.hashrate_th_s


# Figures copied from public listing pages on 27 Dec 2026.
# They are aggregator claims. This desk did not open a vendor PDF and did not
# meter a machine. See the report for the URLs.
CITED = (
    CitedMachine(
        model="Antminer KS7",
        maker="Bitmain",
        algorithm="kHeavyHash",
        hashrate_th_s=40.0,
        watts=3080.0,
        source="two aggregator listings (projecthash, ramzarznegaran)",
        source_date="2026-12-26",
        source_count=2,
        sovereignty=1,
        note="Finished commercial unit. Secondary listings, not a vendor sheet we opened.",
    ),
    CitedMachine(
        model="KAS KS7",
        maker="IceRiver",
        algorithm="kHeavyHash",
        hashrate_th_s=30.0,
        watts=3500.0,
        source="Kryptex device page, asicprofit, projecthash",
        source_date="2026-12-26",
        source_count=3,
        sovereignty=1,
        note="Finished commercial unit. Kryptex page said it was updated 26 Dec 2026.",
    ),
    CitedMachine(
        model="KAS KS7 Lite",
        maker="IceRiver",
        algorithm="kHeavyHash",
        hashrate_th_s=4.2,
        watts=500.0,
        source="projecthash and ramzarznegaran",
        source_date="2026-12-26",
        source_count=2,
        sovereignty=1,
        note="Smaller finished unit. Still a vendor machine. Easier retail shape than a 3 kW box.",
    ),
    CitedMachine(
        model="KS0 Ultra",
        maker="IceRiver",
        algorithm="kHeavyHash",
        hashrate_th_s=0.4,
        watts=100.0,
        source="projecthash listing only",
        source_date="2026-12-26",
        source_count=1,
        sovereignty=1,
        note="Single aggregator. Home-power shape. Not an open design.",
    ),
    CitedMachine(
        model="Antminer KS5 Pro",
        maker="Bitmain",
        algorithm="kHeavyHash",
        hashrate_th_s=21.0,
        watts=3150.0,
        source="projecthash and ramzarznegaran",
        source_date="2026-12-26",
        source_count=2,
        sovereignty=1,
        note="Older finished unit on the same listings. Included so the table is not only the newest names.",
    ),
    CitedMachine(
        model="FPGA, unspecified board",
        maker="open market board, no design measured",
        algorithm="kHeavyHash",
        hashrate_th_s=None,
        watts=None,
        source="none",
        source_date="2026-12-27",
        source_count=0,
        sovereignty=2,
        note="Sovereignty score is the goal (buy a board, load a design). Pool score is unmeasured. Expectation, certainty C: joules per hash lose to the commercial rows. Not a number.",
    ),
    CitedMachine(
        model="home-built ASIC",
        maker="no second source measured",
        algorithm="kHeavyHash",
        hashrate_th_s=None,
        watts=None,
        source="none",
        source_date="2026-12-27",
        source_count=0,
        sovereignty=2,
        note="The research question is whether a second source can exist. It is not a weekend build that matches the commercial rows on watts. Unmeasured.",
    ),
)


def best_cited_joules_per_th(machines: tuple[CitedMachine, ...] = CITED) -> float | None:
    scores = [m.joules_per_th() for m in machines]
    scored = [s for s in scores if s is not None]
    if not scored:
        return None
    return min(scored)


def scorecard(machines: tuple[CitedMachine, ...] = CITED) -> list[dict]:
    best = best_cited_joules_per_th(machines)
    rows = []
    for machine in machines:
        j = machine.joules_per_th()
        if j is None or best is None:
            pool = None
        else:
            # 1.0 matches the best cited figure. Lower means thirstier.
            pool = best / j
        rows.append(
            {
                "model": machine.model,
                "maker": machine.maker,
                "hashrate_th_s": machine.hashrate_th_s,
                "watts": machine.watts,
                "joules_per_th": j,
                "pool_score_vs_best_cited": pool,
                "sovereignty": machine.sovereignty,
                "source_count": machine.source_count,
                "source": machine.source,
                "source_date": machine.source_date,
                "note": machine.note,
            }
        )
    return rows


def maker_count(machines: tuple[CitedMachine, ...] = CITED) -> int:
    """Distinct makers among rows that actually cite a hash and a watt figure."""
    return len({m.maker for m in machines if m.joules_per_th() is not None})


def mined_coin_conversion() -> dict:
    """Draft 03's dollar slice, using the classroom vault rules from Draft 04.

    Price factors are from the mint, not a market path.
    0.80 is the 200% line. 0.40 is par if nobody liquidates.
    0.79 is the first print just under the line.
    """
    return {
        "hold": "The coin stays KAS. No vault, no liquidation line.",
        "sell": "The coin is gone. No KAS upside left on that slice.",
        "mint_minimum_then_hold_through": {
            "at_mint": freshly_mined_slice(1.0),
            "at_the_200_percent_line": freshly_mined_slice(0.80),
            "just_under_the_line": freshly_mined_slice(0.79),
            "sixty_percent_drop_no_liquidation_path": freshly_mined_slice(0.40),
            "deep_drawdown_still_above_par": freshly_mined_slice(0.50),
        },
    }


def machine_as_dict(machine: CitedMachine) -> dict:
    data = asdict(machine)
    data["joules_per_th"] = machine.joules_per_th()
    return data
