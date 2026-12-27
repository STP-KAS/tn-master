"""Monotone intendo resolution for Draft 06.

This is the subset question in the six-pager's monotone family:
the largest subset whose thresholds are all satisfied inside the subset.

It is not threshold FHE, not a designated-verifier proof, and not a
statement that Project Staghunt runs on Kaspa. Non-monotone intendos
are refused, as his text puts them outside the rails.
"""

from __future__ import annotations

from dataclasses import dataclass


class NonMonotoneRefused(ValueError):
    """The rails in the six-pager do not take this intendo."""


@dataclass(frozen=True)
class Intendo:
    agent_id: str
    # Monotone "at least this much" threshold.
    threshold: int
    # Capital this intendo brings if it is inside the qualifying subset.
    capital: int
    kind: str = "monotone_at_least"

    def check(self) -> None:
        if self.kind != "monotone_at_least":
            raise NonMonotoneRefused(
                f"{self.agent_id} is {self.kind}; non-monotone intendos stay outside the rails"
            )
        if self.threshold < 1:
            raise ValueError("threshold must be at least 1")
        if self.capital < 0:
            raise ValueError("capital")
        if not self.agent_id:
            raise ValueError("agent_id")


def largest_headcount_subset(intendos: list[Intendo]) -> list[Intendo]:
    """Largest subset where every member's threshold is <= the subset size.

    Sort by threshold, then id. The k lowest-threshold agents form a feasible
    subset iff the k-th threshold is <= k. If any size-k subset is feasible,
    those k are.
    """
    for item in intendos:
        item.check()
    ordered = sorted(intendos, key=lambda item: (item.threshold, item.agent_id))
    best = 0
    for k in range(1, len(ordered) + 1):
        # A short prefix can fail while a longer one still works.
        if ordered[k - 1].threshold <= k:
            best = k
    chosen = ordered[:best]
    chosen.sort(key=lambda item: item.agent_id)
    return chosen


def largest_capital_subset(intendos: list[Intendo]) -> list[Intendo]:
    """Largest prefix, in threshold order, whose total capital meets every member.

    Sorting by threshold makes the prefix check exact for monotone capital
    thresholds: a size-k feasible subset exists iff the k lowest thresholds
    sum enough capital to cover the k-th threshold.
    """
    for item in intendos:
        item.check()
    ordered = sorted(intendos, key=lambda item: (item.threshold, item.agent_id))
    best = 0
    running = 0
    for k, item in enumerate(ordered, start=1):
        running += item.capital
        if item.threshold <= running:
            best = k
    chosen = ordered[:best]
    chosen.sort(key=lambda item: item.agent_id)
    return chosen


@dataclass(frozen=True)
class Market:
    name: str
    intendos: tuple[Intendo, ...]
    mode: str  # "headcount" or "capital"


@dataclass(frozen=True)
class HuntResult:
    name: str
    fired: bool
    agent_ids: tuple[str, ...]
    capital_used: int


def resolve_market(market: Market) -> HuntResult:
    if market.mode == "headcount":
        chosen = largest_headcount_subset(list(market.intendos))
    elif market.mode == "capital":
        chosen = largest_capital_subset(list(market.intendos))
    else:
        raise ValueError(market.mode)
    capital = sum(item.capital for item in chosen)
    return HuntResult(
        name=market.name,
        fired=len(chosen) > 0,
        agent_ids=tuple(item.agent_id for item in chosen),
        capital_used=capital,
    )


def multiplex(markets: list[Market], shared_capital: int, order: list[str]) -> list[HuntResult]:
    """First fired hunt spends the shared capital. Later hunts see what remains.

    Agents whose capital no longer fits in the remainder are dropped before
    resolution. This is the axiom-3 sketch: the same capital backs several
    markets, and the one that fires first is the one that spends it.
    """
    if shared_capital < 0:
        raise ValueError("shared_capital")
    by_name = {market.name: market for market in markets}
    unknown = [name for name in order if name not in by_name]
    if unknown:
        raise ValueError(f"unknown markets: {unknown}")
    remaining = shared_capital
    results = []
    for name in order:
        market = by_name[name]
        affordable = tuple(item for item in market.intendos if item.capital <= remaining)
        # Scale is not the point. If the shared pool cannot hold the whole
        # qualifying subset's capital, the hunt does not get to spend more
        # than `remaining`. We resolve first, then accept only if it fits.
        resolved = resolve_market(Market(market.name, affordable, market.mode))
        if resolved.fired and resolved.capital_used <= remaining and resolved.capital_used > 0:
            remaining -= resolved.capital_used
            results.append(resolved)
        elif resolved.fired and resolved.capital_used == 0:
            results.append(resolved)
        else:
            results.append(
                HuntResult(name=name, fired=False, agent_ids=(), capital_used=0)
            )
    return results


def dac_payoff(*, benefit: int, show_up_cost: int, fail_reward: int, funded: bool) -> dict:
    """Numeric sketch. Not a proof that joining is dominant in his full game.

    If the fail reward is funded and covers the show-up cost, failing still
    pays the participant. If it is not funded, failing pays nothing and the
    sketch has reverted to an ordinary assurance contract.
    """
    if benefit < 0 or show_up_cost < 0 or fail_reward < 0:
        raise ValueError("payoffs must be non-negative")
    reward = fail_reward if funded else 0
    return {
        "funded": funded,
        "payoff_if_hunt_succeeds": benefit - show_up_cost,
        "payoff_if_hunt_fails": reward - show_up_cost,
        "fail_reward_covers_show_up": reward >= show_up_cost,
        "label": (
            "fail reward covers the show-up cost in this sketch"
            if reward >= show_up_cost
            else "reverts to an assurance contract in this sketch"
        ),
    }


def manipulation_window_seconds(blocks_after_threshold: int, blocks_per_second: float = 10.0) -> float:
    """Public block-interval arithmetic. Not an inclusion measurement.

    Kaspalytics lists about 10 blocks per second. One block of wait is
    `1 / blocks_per_second` seconds. A live confirmation time replaces this
    number when we have one. It does not make Project Staghunt a Kaspa deployment.
    """
    if blocks_after_threshold < 0:
        raise ValueError("blocks")
    if blocks_per_second <= 0:
        raise ValueError("blocks_per_second")
    return blocks_after_threshold / blocks_per_second


def canonical_subset_document(chosen: list[Intendo], mode: str) -> dict:
    """Public document whose hash can be the on-chain commitment."""
    return {
        "v": 1,
        "mode": mode,
        "agents": [
            {"id": item.agent_id, "threshold": item.threshold, "capital": item.capital}
            for item in sorted(chosen, key=lambda item: item.agent_id)
        ],
    }
