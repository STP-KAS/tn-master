"""Chromatic subsidy in KAS per second.

The public consensus table for 1 block per second is
floor(44_000_000_000 / 2^(month/12)) in IEEE-754 binary64, then truncated
toward zero. A higher block rate splits that same per-second amount across
more blocks (with a documented whole-emission round-up of tens of KAS). This
module reports the per-second schedule, which is the quantity Draft 01 asks
for.

Certainty A for the halving arithmetic. Not a quote of this month's reward.
"""

from __future__ import annotations

import math

SOMPI_PER_KAS = 100_000_000
# Sompi per block at 1 block per second, first deflationary month.
INITIAL_SUBSIDY_SOMPI = 44_000_000_000
PRE_DEFLATIONARY_KAS_PER_SEC = 500
# Half a year of 365.25 days, minus the three-day launch outage in the
# consensus comment. Seconds, not a calendar claim about "today".
PRE_DEFLATIONARY_SECONDS = 15_778_800 - 259_200
SECONDS_PER_MONTH = 2_629_800  # 365.25 / 12 days
MONTHS_IN_TABLE = 426
MONTHS_PER_OCTAVE = 12


def subsidy_sompi_per_sec(month: int) -> int:
    """Sompi minted per second in deflationary month `month` (0-based)."""
    if month < 0:
        raise ValueError("month must be >= 0")
    if month >= MONTHS_IN_TABLE:
        return 0
    # Binary64 division matches the published table at the checkpoints we pin.
    value = INITIAL_SUBSIDY_SOMPI / math.pow(2.0, month / 12.0)
    return int(value)  # trunc toward 0, same as the integer cast in consensus


def subsidy_kas_per_sec(month: int) -> float:
    return subsidy_sompi_per_sec(month) / SOMPI_PER_KAS


def octave_of(month: int) -> int:
    if month < 0:
        raise ValueError("month must be >= 0")
    return month // MONTHS_PER_OCTAVE


def month_of_octave(octave: int) -> int:
    if octave < 0:
        raise ValueError("octave must be >= 0")
    return octave * MONTHS_PER_OCTAVE
