"""Classroom arithmetic for Draft 04. Not Kaspa Dollar. Not their covenant."""

from __future__ import annotations

import random
from dataclasses import asdict, dataclass

# Preliminary ratios from their how-it-works page, as the drafts recorded them.
# Parameters can change. These are not law.
MINT_RATIO = 2.50
LIQUIDATION_RATIO = 2.00
PAR_RATIO = 1.00

# As recorded by this desk on 24 Dec 2026. Not re-read on their site this session.
ORACLE_MAX_HOURLY_MOVE = 0.25
ORACLE_STALE_MINUTES = 30
ORACLE_SOURCE_NOTE = (
    "25 percent per hour and a 30-minute stale pause are from this desk's "
    "24 Dec 2026 reading. Re-read their pages before treating either as live."
)


def drop_to_ratio(start_ratio: float, line: float) -> float:
    """Fraction of price decline that takes `start_ratio` down to `line`."""
    if start_ratio <= 0 or line <= 0:
        raise ValueError("ratios must be positive")
    if line > start_ratio:
        raise ValueError("line is above the start ratio")
    return 1.0 - (line / start_ratio)


def ratio_after_price_factor(start_ratio: float, price_factor: float) -> float:
    if price_factor < 0:
        raise ValueError("price factor")
    return start_ratio * price_factor


@dataclass(frozen=True)
class VaultView:
    start_ratio: float
    price_factor_from_mint: float
    ratio: float
    below_liquidation: bool
    below_par: bool

    def as_dict(self) -> dict:
        return asdict(self)


def view_vault(price_factor_from_mint: float, start_ratio: float = MINT_RATIO) -> VaultView:
    ratio = ratio_after_price_factor(start_ratio, price_factor_from_mint)
    return VaultView(
        start_ratio=start_ratio,
        price_factor_from_mint=price_factor_from_mint,
        ratio=ratio,
        below_liquidation=ratio < LIQUIDATION_RATIO,
        below_par=ratio < PAR_RATIO,
    )


@dataclass(frozen=True)
class FairRestore:
    """Restore toward the liquidation line with no bonus.

    Their pages may include a penalty. This desk did not code one.
    Valid only while collateral value still covers the debt (ratio >= par).
    """

    applicable: bool
    reason: str
    debt_repaid_share: float
    collateral_value_seized_share: float
    collateral_kas_remaining_share: float
    debt_remaining_share: float
    ratio_after: float | None

    def as_dict(self) -> dict:
        return asdict(self)


def fair_restore(ratio: float) -> FairRestore:
    if ratio >= LIQUIDATION_RATIO:
        return FairRestore(
            applicable=False,
            reason="at or above the liquidation line; nothing to restore",
            debt_repaid_share=0.0,
            collateral_value_seized_share=0.0,
            collateral_kas_remaining_share=1.0,
            debt_remaining_share=1.0,
            ratio_after=ratio,
        )
    if ratio <= PAR_RATIO:
        return FairRestore(
            applicable=False,
            reason="at or below par backing; repaying the debt uses up the collateral and leaves no 200% vault",
            debt_repaid_share=0.0,
            collateral_value_seized_share=0.0,
            collateral_kas_remaining_share=1.0,
            debt_remaining_share=1.0,
            ratio_after=None,
        )
    # d/D = LIQUIDATION_RATIO - ratio, from (C*P - d) / (D - d) = LIQUIDATION_RATIO
    # with c*P = d (no bonus). Collateral value share seized is d / (C*P) = (d/D) / ratio.
    repaid = LIQUIDATION_RATIO - ratio
    seized_value_share = repaid / ratio
    return FairRestore(
        applicable=True,
        reason="fair restore to the liquidation line, no penalty assumed",
        debt_repaid_share=repaid,
        collateral_value_seized_share=seized_value_share,
        collateral_kas_remaining_share=1.0 - seized_value_share,
        debt_remaining_share=1.0 - repaid,
        ratio_after=LIQUIDATION_RATIO,
    )


def freshly_mined_slice(price_factor_from_mint: float) -> dict:
    """What a coin locked at the minimum mint ratio becomes after a price factor.

    Shares are of the original locked KAS and of the KSD minted against it.
    """
    opened = view_vault(1.0)
    marked = view_vault(price_factor_from_mint)
    restore = fair_restore(marked.ratio)
    return {
        "mint_ratio": opened.ratio,
        "ksd_per_kas_locked_at_mint_price": 1.0 / MINT_RATIO,
        "marked": marked.as_dict(),
        "fair_restore": restore.as_dict(),
    }


# --- buffer truth table -------------------------------------------------------

BUFFER_ROWS = (
    {
        "rule": "cannot_spend",
        "single_vault_ratio_changes": False,
        "who_decides": "nobody",
        "freeze_switch_risk": False,
        "helps_a_vault": False,
        "note": "A pile that cannot move is a monument. It does not pay a liquidator.",
    },
    {
        "rule": "spend_to_liquidator",
        "single_vault_ratio_changes": False,
        "who_decides": "the covenant, on a public condition",
        "freeze_switch_risk": False,
        "helps_a_vault": False,
        "note": (
            "Paying a liquidator from a second pile does not, by itself, change "
            "this vault's collateral or debt. It changes the liquidator's incentive. "
            "The vault ratio moves only if the spend is defined to touch that vault."
        ),
    },
    {
        "rule": "spend_only_to_buy_and_burn",
        "single_vault_ratio_changes": False,
        "who_decides": "the covenant, on a public condition",
        "freeze_switch_risk": False,
        "helps_a_vault": False,
        "note": (
            "Burning KSD from the market can lift a system-wide price of KSD. "
            "It does not change one vault's KAS collateral or its KSD debt unless "
            "the burned KSD is that vault's debt. Not assumed here."
        ),
    },
    {
        "rule": "admin_key",
        "single_vault_ratio_changes": True,
        "who_decides": "the key holder",
        "freeze_switch_risk": True,
        "helps_a_vault": True,
        "note": "An operator who can move the pool can also choose not to. That is a freeze switch.",
    },
)


def buffer_truth_table() -> list[dict]:
    return [dict(row) for row in BUFFER_ROWS]


# --- cohort -------------------------------------------------------------------

@dataclass(frozen=True)
class CohortSpec:
    seed: int
    entry_prices: tuple[float, ...]
    spot_path: tuple[float, ...]


def default_cohort() -> CohortSpec:
    """Deterministic scenario. Not a forecast.

    Three entry clusters and a grind path, so crossings arrive in waves.
    A separate one-step crash is computed in `crash_crossings`.
    """
    entries = (1.0,) * 80 + (1.2,) * 80 + (2.0,) * 80
    path = (2.2, 1.55, 1.00, 0.90, 0.70)
    return CohortSpec(seed=20261227, entry_prices=entries, spot_path=path)


def crossings_along_path(spec: CohortSpec) -> list[dict]:
    """Count vaults that first print under the liquidation line on each step."""
    still_safe = [True] * len(spec.entry_prices)
    rows = []
    for step, spot in enumerate(spec.spot_path):
        newly = 0
        unbacked = 0
        restorable = 0
        kas_seized_per_kas_locked = 0.0
        for i, entry in enumerate(spec.entry_prices):
            if not still_safe[i]:
                continue
            ratio = MINT_RATIO * (spot / entry)
            if ratio < LIQUIDATION_RATIO:
                still_safe[i] = False
                newly += 1
                restore = fair_restore(ratio)
                if restore.applicable:
                    restorable += 1
                    kas_seized_per_kas_locked += restore.collateral_value_seized_share
                else:
                    unbacked += 1
        rows.append(
            {
                "step": step,
                "spot": spot,
                "newly_below_liquidation": newly,
                "of_which_fair_restore_works": restorable,
                "of_which_already_under_par": unbacked,
                "mean_collateral_value_share_seized_on_restorable": (
                    kas_seized_per_kas_locked / restorable if restorable else 0.0
                ),
            }
        )
    return rows


def crash_crossings(entry_prices: tuple[float, ...], spot_before: float, spot_after: float) -> dict:
    """One oracle update. How many vaults cross together."""
    before = 0
    after = 0
    under_par = 0
    for entry in entry_prices:
        ratio_before = MINT_RATIO * (spot_before / entry)
        ratio_after = MINT_RATIO * (spot_after / entry)
        if ratio_before >= LIQUIDATION_RATIO:
            before += 1
        if ratio_before >= LIQUIDATION_RATIO and ratio_after < LIQUIDATION_RATIO:
            after += 1
            if ratio_after < PAR_RATIO:
                under_par += 1
    return {
        "spot_before": spot_before,
        "spot_after": spot_after,
        "safe_before": before,
        "crossed_on_this_update": after,
        "crossed_and_already_under_par": under_par,
        "vaults": len(entry_prices),
    }


# --- oracle lag ---------------------------------------------------------------

def stored_price_step(stored: float, spot: float, max_move: float = ORACLE_MAX_HOURLY_MOVE) -> float:
    """Move the stored price toward spot by at most `max_move` (a fraction)."""
    if stored <= 0 or spot <= 0:
        raise ValueError("prices must be positive")
    if max_move < 0:
        raise ValueError("max_move")
    low = stored * (1.0 - max_move)
    high = stored * (1.0 + max_move)
    return min(high, max(low, spot))


def oracle_lag_hours(
    entry_price: float,
    spot_path: tuple[float, ...],
    *,
    start_stored: float | None = None,
) -> list[dict]:
    """Hours where spot is already under the line and the stored price is not.

    Liquidation, in the recorded design, looks at the stored price.
    """
    stored = entry_price if start_stored is None else start_stored
    rows = []
    for hour, spot in enumerate(spot_path):
        stored = stored_price_step(stored, spot)
        spot_ratio = MINT_RATIO * (spot / entry_price)
        stored_ratio = MINT_RATIO * (stored / entry_price)
        rows.append(
            {
                "hour": hour,
                "spot": spot,
                "stored": stored,
                "spot_below_liquidation": spot_ratio < LIQUIDATION_RATIO,
                "stored_below_liquidation": stored_ratio < LIQUIDATION_RATIO,
                "liquidation_waiting_on_oracle": (
                    spot_ratio < LIQUIDATION_RATIO and stored_ratio >= LIQUIDATION_RATIO
                ),
            }
        )
    return rows


def seeded_entry_sample(n: int, seed: int, low: float, high: float) -> tuple[float, ...]:
    rng = random.Random(seed)
    return tuple(rng.uniform(low, high) for _ in range(n))
