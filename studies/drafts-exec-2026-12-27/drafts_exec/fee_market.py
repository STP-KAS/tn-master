"""Scenario identities for Draft 01. Not a forecast and not a fee policy."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

from drafts_exec.subsidy import (
    MONTHS_PER_OCTAVE,
    subsidy_kas_per_sec,
)

RAILS = (
    "payments",
    "covenants",
    "naming",
    "defi",
    "messaging",
    "sequencing",
    "residual",
)

# Their public cumulative claim, used only as a scale comparison against
# one day of subsidy. Not a measured fee rate. Draft 02 records the claim.
K_NAMING_CUMULATIVE_KAS = 37_000
SECONDS_PER_DAY = 86_400

# Assumption knob, not a desk measurement of miner power cost.
# Cost fiat per second stays equal to this fraction of octave-0 subsidy fiat
# at price index 1. Default 0.5 means cost equals 220 KAS of fiat per second
# when the price index is 1 (half of the 440 KAS/s opening subsidy).
DEFAULT_COST_FRACTION_OF_MONTH0 = 0.5


@dataclass(frozen=True)
class FeeSplit:
    name: str
    plan: bool
    kas_per_sec_by_rail: dict[str, float]
    note: str

    def total_kas_per_sec(self) -> float:
        return sum(self.kas_per_sec_by_rail.values())

    def validate(self) -> None:
        unknown = set(self.kas_per_sec_by_rail) - set(RAILS)
        if unknown:
            raise ValueError(f"unknown rails: {sorted(unknown)}")
        if any(v < 0 for v in self.kas_per_sec_by_rail.values()):
            raise ValueError("negative fee")


def _rails(**kwargs: float) -> dict[str, float]:
    missing = set(RAILS) - set(kwargs)
    if missing:
        raise ValueError(f"missing rails: {sorted(missing)}")
    return dict(kwargs)


def zero_fees() -> FeeSplit:
    return FeeSplit(
        name="zero_fees",
        plan=True,
        kas_per_sec_by_rail=_rails(
            payments=0, covenants=0, naming=0, defi=0, messaging=0, sequencing=0, residual=0
        ),
        note="No fee habit. The row exists so a price path cannot hide it.",
    )


def multi_rail(each: float = 0.05) -> FeeSplit:
    return FeeSplit(
        name="multi_rail_modest",
        plan=True,
        kas_per_sec_by_rail=_rails(
            payments=each,
            covenants=each,
            naming=each,
            defi=each,
            messaging=each,
            sequencing=each,
            residual=each,
        ),
        note="Assumption. Each rail pays the same small ongoing rate. Not counted from chain data.",
    )


def one_rail(rail: str = "naming", total: float = 0.35) -> FeeSplit:
    amounts = {name: 0.0 for name in RAILS}
    amounts[rail] = total
    return FeeSplit(
        name=f"one_rail_{rail}",
        plan=False,
        kas_per_sec_by_rail=amounts,
        note="Refused as a plan. One rail's quiet month is every miner's quiet month.",
    )


def spike_then_nothing(spike_kas_per_sec: float = 100.0) -> FeeSplit:
    # The split is the spike month only. The following month is zero_fees.
    # Stored as one rail, residual, so it cannot be mistaken for ordinary demand.
    amounts = {name: 0.0 for name in RAILS}
    amounts["residual"] = spike_kas_per_sec
    return FeeSplit(
        name="not_a_plan_spike",
        plan=False,
        kas_per_sec_by_rail=amounts,
        note="Refused as a plan. A one-month spike is not next month's power bill.",
    )


@dataclass(frozen=True)
class PricePath:
    name: str
    note: str

    def index_at_octave(self, octave: int) -> float:
        if self.name == "flat":
            return 1.0
        if self.name == "up_double_each_octave":
            return float(2**octave)
        if self.name == "down_half_each_octave":
            return float(2**-octave)
        raise ValueError(self.name)


PRICE_PATHS = (
    PricePath("flat", "Price index stays 1. Not a market quote."),
    PricePath("up_double_each_octave", "Index doubles every octave. The path that keeps subsidy fiat still. Not a forecast."),
    PricePath("down_half_each_octave", "Index halves every octave. Included so the up path is not the only row."),
)


@dataclass(frozen=True)
class OctaveRow:
    octave: int
    month: int
    price_path: str
    fee_split: str
    plan: bool
    subsidy_kas_per_sec: float
    price_index: float
    subsidy_fiat_per_sec: float
    fee_kas_per_sec: float
    fee_fiat_per_sec: float
    miner_fiat_per_sec: float
    fee_share_of_pay: float
    cost_fiat_per_sec: float
    fiat_gap_per_sec: float
    fee_kas_gap_per_sec: float
    covers_cost: bool
    hashrate_index: float
    user_fee_kas_per_tx: float | None
    rails_kas_per_sec: dict[str, float] = field(default_factory=dict)

    def as_dict(self) -> dict:
        return asdict(self)


def cost_fiat_per_sec(fraction: float = DEFAULT_COST_FRACTION_OF_MONTH0) -> float:
    """Fiat per second, in price-index units, constant across octaves."""
    if fraction < 0:
        raise ValueError("fraction")
    return subsidy_kas_per_sec(0) * fraction


def evaluate_octave(
    octave: int,
    price: PricePath,
    fees: FeeSplit,
    *,
    cost_fraction: float = DEFAULT_COST_FRACTION_OF_MONTH0,
    user_tx_per_sec: float | None = None,
) -> OctaveRow:
    fees.validate()
    month = octave * MONTHS_PER_OCTAVE
    subsidy = subsidy_kas_per_sec(month)
    price_index = price.index_at_octave(octave)
    fee_kas = fees.total_kas_per_sec()
    subsidy_fiat = subsidy * price_index
    fee_fiat = fee_kas * price_index
    miner = subsidy_fiat + fee_fiat
    cost = cost_fiat_per_sec(cost_fraction)
    # Positive gap means miners are short in fiat per second.
    fiat_gap = cost - miner
    # Extra KAS/s of fees that would close the gap at this price index.
    # Negative means fees could fall by that much and still cover.
    fee_kas_gap = fiat_gap / price_index
    share = 0.0 if miner == 0 else fee_fiat / miner
    # Scenario response only. Pay at or above cost keeps the index at 1.
    # Below cost the index scales with pay/cost. Not a hashrate measurement.
    hashrate_index = 1.0 if cost == 0 or miner >= cost else miner / cost
    user_fee = None
    if user_tx_per_sec is not None:
        if user_tx_per_sec <= 0:
            raise ValueError("user_tx_per_sec")
        user_fee = fee_kas / user_tx_per_sec
    return OctaveRow(
        octave=octave,
        month=month,
        price_path=price.name,
        fee_split=fees.name,
        plan=fees.plan,
        subsidy_kas_per_sec=subsidy,
        price_index=price_index,
        subsidy_fiat_per_sec=subsidy_fiat,
        fee_kas_per_sec=fee_kas,
        fee_fiat_per_sec=fee_fiat,
        miner_fiat_per_sec=miner,
        fee_share_of_pay=share,
        cost_fiat_per_sec=cost,
        fiat_gap_per_sec=fiat_gap,
        fee_kas_gap_per_sec=fee_kas_gap,
        covers_cost=miner >= cost,
        hashrate_index=hashrate_index,
        user_fee_kas_per_tx=user_fee,
        rails_kas_per_sec=dict(fees.kas_per_sec_by_rail),
    )


def first_short_octave(
    price: PricePath,
    fees: FeeSplit,
    *,
    cost_fraction: float = DEFAULT_COST_FRACTION_OF_MONTH0,
    max_octave: int = 16,
) -> int | None:
    for octave in range(max_octave + 1):
        row = evaluate_octave(octave, price, fees, cost_fraction=cost_fraction)
        if not row.covers_cost:
            return octave
    return None


def naming_scale_table(octaves: range = range(0, 9)) -> list[dict]:
    """Compare the stated 37_000 KAS cumulative sum with one day of subsidy."""
    rows = []
    for octave in octaves:
        per_sec = subsidy_kas_per_sec(octave * MONTHS_PER_OCTAVE)
        per_day = per_sec * SECONDS_PER_DAY
        rows.append(
            {
                "octave": octave,
                "subsidy_kas_per_day": per_day,
                "stated_cumulative_kas": K_NAMING_CUMULATIVE_KAS,
                "cumulative_as_share_of_one_day": (
                    K_NAMING_CUMULATIVE_KAS / per_day if per_day else None
                ),
            }
        )
    return rows


def standard_rows(
    *,
    octaves: range = range(0, 9),
    cost_fraction: float = DEFAULT_COST_FRACTION_OF_MONTH0,
    user_tx_per_sec: float = 2.0,
) -> list[OctaveRow]:
    """The scenario pack Draft 01 asked to be able to show."""
    packs = (
        (PRICE_PATHS[0], zero_fees()),
        (PRICE_PATHS[0], multi_rail()),
        (PRICE_PATHS[0], one_rail()),
        (PRICE_PATHS[1], zero_fees()),
        (PRICE_PATHS[2], multi_rail()),
    )
    rows: list[OctaveRow] = []
    for price, fees in packs:
        for octave in octaves:
            rows.append(
                evaluate_octave(
                    octave,
                    price,
                    fees,
                    cost_fraction=cost_fraction,
                    user_tx_per_sec=user_tx_per_sec,
                )
            )
    # Spike is a two-month story at octave 0's subsidy, not an octave series.
    return rows
