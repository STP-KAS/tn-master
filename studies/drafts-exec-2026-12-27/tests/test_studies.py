"""Unit tests for the six-study simulators. No network."""

from __future__ import annotations

import unittest

from drafts_exec.fee_market import (
    K_NAMING_CUMULATIVE_KAS,
    evaluate_octave,
    first_short_octave,
    multi_rail,
    naming_scale_table,
    one_rail,
    zero_fees,
    PRICE_PATHS,
)
from drafts_exec.hardware import best_cited_joules_per_th, maker_count, scorecard
from drafts_exec.intendo import (
    Intendo,
    Market,
    NonMonotoneRefused,
    canonical_subset_document,
    dac_payoff,
    largest_capital_subset,
    largest_headcount_subset,
    manipulation_window_seconds,
    multiplex,
)
from drafts_exec.ksd import (
    LIQUIDATION_RATIO,
    MINT_RATIO,
    PAR_RATIO,
    buffer_truth_table,
    crash_crossings,
    crossings_along_path,
    default_cohort,
    drop_to_ratio,
    fair_restore,
    freshly_mined_slice,
    oracle_lag_hours,
    view_vault,
)
from drafts_exec.payload import (
    KIND_COMMITMENT,
    PAYLOAD_LEN,
    build_payload,
    matches,
    parse_payload,
)
from drafts_exec.subsidy import (
    PRE_DEFLATIONARY_KAS_PER_SEC,
    subsidy_kas_per_sec,
    subsidy_sompi_per_sec,
)
from drafts_exec.superapp import (
    FIRST_CHAIN_JOB,
    FIRST_LOCAL_JOB,
    ChainRefusal,
    LocalAgent,
    MessageStore,
    ChainPort,
    has_spend_key,
)


class SubsidyTests(unittest.TestCase):
    def test_opening_and_halvings(self):
        self.assertEqual(PRE_DEFLATIONARY_KAS_PER_SEC, 500)
        self.assertEqual(subsidy_sompi_per_sec(0), 44_000_000_000)
        self.assertEqual(subsidy_kas_per_sec(0), 440.0)
        self.assertEqual(subsidy_kas_per_sec(12), 220.0)
        self.assertEqual(subsidy_kas_per_sec(24), 110.0)
        self.assertEqual(subsidy_kas_per_sec(60), 13.75)
        self.assertEqual(subsidy_sompi_per_sec(1), 41_530_469_757)
        self.assertEqual(subsidy_sompi_per_sec(426), 0)

    def test_month_one_matches_consensus_table(self):
        # First step of the published 1-BPS table.
        self.assertEqual(subsidy_sompi_per_sec(2), 39_199_543_598)


class FeeTests(unittest.TestCase):
    def test_flat_zero_fee_shortfall(self):
        flat = PRICE_PATHS[0]
        self.assertEqual(first_short_octave(flat, zero_fees()), 2)
        row = evaluate_octave(2, flat, zero_fees())
        self.assertEqual(row.subsidy_kas_per_sec, 110.0)
        self.assertEqual(row.cost_fiat_per_sec, 220.0)
        self.assertAlmostEqual(row.fee_kas_gap_per_sec, 110.0)
        self.assertFalse(row.covers_cost)
        covered = evaluate_octave(1, flat, zero_fees())
        self.assertTrue(covered.covers_cost)
        self.assertAlmostEqual(covered.fee_kas_gap_per_sec, 0.0)

    def test_modest_multi_rail_does_not_move_the_octave(self):
        flat = PRICE_PATHS[0]
        self.assertEqual(first_short_octave(flat, multi_rail()), 2)
        row = evaluate_octave(2, flat, multi_rail(), user_tx_per_sec=50)
        self.assertAlmostEqual(row.fee_kas_per_sec, 0.35)
        self.assertAlmostEqual(row.user_fee_kas_per_tx, 0.35 / 50)
        self.assertAlmostEqual(sum(row.rails_kas_per_sec.values()), 0.35)

    def test_price_up_keeps_subsidy_fiat_and_builds_no_fee_habit(self):
        up = PRICE_PATHS[1]
        for octave in range(0, 6):
            row = evaluate_octave(octave, up, zero_fees())
            self.assertAlmostEqual(row.subsidy_fiat_per_sec, 440.0)
            self.assertEqual(row.fee_share_of_pay, 0.0)
            self.assertTrue(row.covers_cost)

    def test_one_rail_is_not_a_plan(self):
        fees = one_rail()
        self.assertFalse(fees.plan)
        self.assertEqual(fees.kas_per_sec_by_rail["naming"], 0.35)
        self.assertEqual(sum(v for k, v in fees.kas_per_sec_by_rail.items() if k != "naming"), 0.0)

    def test_naming_sum_is_a_stock_not_a_rate(self):
        rows = naming_scale_table(range(0, 1))
        self.assertEqual(rows[0]["stated_cumulative_kas"], K_NAMING_CUMULATIVE_KAS)
        self.assertAlmostEqual(rows[0]["subsidy_kas_per_day"], 440.0 * 86400)
        self.assertLess(rows[0]["cumulative_as_share_of_one_day"], 0.01)


class KsdTests(unittest.TestCase):
    def test_lines_from_a_fresh_mint(self):
        self.assertAlmostEqual(drop_to_ratio(MINT_RATIO, LIQUIDATION_RATIO), 0.20)
        self.assertAlmostEqual(drop_to_ratio(MINT_RATIO, PAR_RATIO), 0.60)
        on_line = view_vault(0.80)
        self.assertAlmostEqual(on_line.ratio, 2.0)
        self.assertFalse(on_line.below_liquidation)
        under = view_vault(0.79)
        self.assertTrue(under.below_liquidation)
        par = view_vault(0.40)
        self.assertAlmostEqual(par.ratio, 1.0)
        self.assertFalse(par.below_par)

    def test_fair_restore_just_under_the_line(self):
        restore = fair_restore(view_vault(0.79).ratio)
        self.assertTrue(restore.applicable)
        self.assertAlmostEqual(restore.ratio_after, LIQUIDATION_RATIO)
        self.assertGreater(restore.debt_repaid_share, 0.0)
        self.assertLess(restore.debt_repaid_share, 0.05)

    def test_sixty_percent_drop_is_par_and_cannot_be_fairly_restored_if_deeper(self):
        self.assertFalse(fair_restore(1.0).applicable)
        self.assertIn("par", fair_restore(1.0).reason)
        deeper = freshly_mined_slice(0.39)
        self.assertTrue(deeper["marked"]["below_par"])
        self.assertFalse(deeper["fair_restore"]["applicable"])

    def test_markup_moves_the_line(self):
        # Price doubles after a 250% mint. Ratio becomes 500%.
        marked = view_vault(2.0)
        self.assertAlmostEqual(marked.ratio, 5.0)
        self.assertAlmostEqual(drop_to_ratio(marked.ratio, LIQUIDATION_RATIO), 0.60)

    def test_buffer_cannot_spend_does_not_help(self):
        rows = {row["rule"]: row for row in buffer_truth_table()}
        self.assertFalse(rows["cannot_spend"]["helps_a_vault"])
        self.assertFalse(rows["cannot_spend"]["single_vault_ratio_changes"])
        self.assertTrue(rows["admin_key"]["freeze_switch_risk"])
        self.assertTrue(rows["admin_key"]["single_vault_ratio_changes"])

    def test_cohort_waves_and_one_step_crash(self):
        spec = default_cohort()
        self.assertEqual(spec.seed, 20261227)
        waves = crossings_along_path(spec)
        newly = [row["newly_below_liquidation"] for row in waves]
        self.assertEqual(newly, [0, 80, 0, 80, 80])
        crash = crash_crossings(spec.entry_prices, 2.2, 0.70)
        self.assertEqual(crash["crossed_on_this_update"], 240)
        self.assertGreater(crash["crossed_and_already_under_par"], 0)

    def test_fresh_mint_cushion_is_narrower_than_the_hourly_bound(self):
        # From a fresh 250% mint the line is 20% away, and the recorded bound is 25%.
        # One hour of the bound already walks through the cushion.
        rows = oracle_lag_hours(1.0, (0.60,))
        self.assertAlmostEqual(rows[0]["stored"], 0.75)
        self.assertTrue(rows[0]["spot_below_liquidation"])
        self.assertTrue(rows[0]["stored_below_liquidation"])
        self.assertFalse(rows[0]["liquidation_waiting_on_oracle"])

    def test_oracle_lag_after_a_markup(self):
        # Collateral marked up to 2, then spot crashes to 0.5 and stays there.
        rows = oracle_lag_hours(1.0, (0.50, 0.50, 0.50, 0.50), start_stored=2.0)
        self.assertTrue(rows[0]["liquidation_waiting_on_oracle"])
        self.assertGreater(rows[0]["stored"], 0.80)
        self.assertTrue(any(not row["liquidation_waiting_on_oracle"] and row["stored_below_liquidation"] for row in rows[1:]))


class HardwareTests(unittest.TestCase):
    def test_best_cited_is_the_40_th_listing(self):
        self.assertAlmostEqual(best_cited_joules_per_th(), 3080.0 / 40.0)
        rows = {row["model"]: row for row in scorecard()}
        self.assertAlmostEqual(rows["Antminer KS7"]["pool_score_vs_best_cited"], 1.0)
        self.assertLess(rows["KAS KS7"]["pool_score_vs_best_cited"], 1.0)
        self.assertIsNone(rows["FPGA, unspecified board"]["pool_score_vs_best_cited"])
        self.assertEqual(rows["FPGA, unspecified board"]["sovereignty"], 2)
        self.assertGreaterEqual(maker_count(), 2)

    def test_scores_stay_separate(self):
        rows = scorecard()
        for row in rows:
            if row["sovereignty"] == 2:
                self.assertIsNone(row["pool_score_vs_best_cited"])


class IntendoTests(unittest.TestCase):
    def test_headcount_largest_subset(self):
        agents = [
            Intendo("a", 2, 1),
            Intendo("b", 2, 1),
            Intendo("c", 4, 1),
            Intendo("d", 5, 1),
        ]
        chosen = largest_headcount_subset(agents)
        self.assertEqual([item.agent_id for item in chosen], ["a", "b"])

    def test_headcount_all_in_when_thresholds_fit(self):
        agents = [Intendo(str(i), 3, 1) for i in range(3)]
        self.assertEqual(len(largest_headcount_subset(agents)), 3)

    def test_capital_subset(self):
        agents = [
            Intendo("a", 10, 6),
            Intendo("b", 10, 6),
            Intendo("c", 30, 6),
        ]
        chosen = largest_capital_subset(agents)
        self.assertEqual([item.agent_id for item in chosen], ["a", "b"])

    def test_non_monotone_refused(self):
        bad = Intendo("cap", 3, 1, kind="only_if_under_size")
        with self.assertRaises(NonMonotoneRefused):
            largest_headcount_subset([bad])

    def test_multiplex_first_hunt_spends(self):
        shared = [
            Intendo("a", 2, 10),
            Intendo("b", 2, 10),
        ]
        first = Market("pool", tuple(shared), "headcount")
        second = Market("exit", tuple(shared), "headcount")
        results = multiplex([first, second], shared_capital=20, order=["pool", "exit"])
        self.assertTrue(results[0].fired)
        self.assertEqual(results[0].capital_used, 20)
        self.assertFalse(results[1].fired)

    def test_dac_unfunded_reverts(self):
        funded = dac_payoff(benefit=10, show_up_cost=3, fail_reward=3, funded=True)
        unfunded = dac_payoff(benefit=10, show_up_cost=3, fail_reward=3, funded=False)
        self.assertTrue(funded["fail_reward_covers_show_up"])
        self.assertFalse(unfunded["fail_reward_covers_show_up"])
        self.assertIn("assurance", unfunded["label"])

    def test_window_arithmetic(self):
        self.assertAlmostEqual(manipulation_window_seconds(1, 10), 0.1)
        chosen = largest_headcount_subset([Intendo("a", 1, 5), Intendo("b", 1, 5)])
        doc = canonical_subset_document(chosen, "headcount")
        self.assertEqual(len(doc["agents"]), 2)


class PayloadTests(unittest.TestCase):
    def test_round_trip(self):
        blob = b"bulk stays off chain"
        payload = build_payload(KIND_COMMITMENT, blob)
        self.assertEqual(len(payload), PAYLOAD_LEN)
        self.assertTrue(matches(payload, blob))
        self.assertFalse(matches(payload, b"other"))
        parsed = parse_payload(payload)
        self.assertEqual(parsed["kind_name"], "commitment")
        self.assertNotIn(blob, payload)


class SuperappTests(unittest.TestCase):
    def test_message_stays_off_chain_and_agent_cannot_spend(self):
        store = MessageStore()
        chain = ChainPort()
        agent = LocalAgent(store, chain)
        self.assertEqual(FIRST_LOCAL_JOB, "message")
        self.assertEqual(FIRST_CHAIN_JOB, "confirmed_payment")
        self.assertFalse(has_spend_key(agent))
        store.append("t", "message-body: hello")
        self.assertIn("Draft reply", agent.draft_reply("t"))
        self.assertEqual(chain.log, [])
        with self.assertRaises(ChainRefusal):
            chain.commit("commitment", b"message-body: hello")
        prepared = agent.prepare_payment("desk", 1_000_000, "classroom")
        with self.assertRaises(ChainRefusal):
            agent.confirm_and_send(prepared, False)
        sent = agent.confirm_and_send(prepared, True)
        self.assertTrue(sent["accepted_locally"])
        self.assertEqual(chain.log[0]["kind"], "payment_intent")
        self.assertNotIn("hello", str(chain.log))


class AuditRegressionTests(unittest.TestCase):
    """Added by the TN10 ops audit on 27 Dec 2026."""

    def test_report_formatter_keeps_integer_trailing_zeros(self):
        from drafts_exec.reports import _n

        self.assertEqual(_n(38016000.0, 0), "38016000")
        self.assertEqual(_n(3500.0, 0), "3500")
        self.assertEqual(_n(440.0), "440")
        self.assertEqual(_n(0.50, 2), "0.5")
        self.assertEqual(_n(0.0), "0")

    def test_offchain_documents_keep_the_crlf_bytes_hashed_on_tn14(self):
        # The desktop hashed the CRLF bytes. Git stores LF unless the path is -text,
        # and a Linux checkout would then hash differently from the mined payloads.
        import hashlib
        from pathlib import Path

        from drafts_exec.payload import build_payload, matches

        root = Path(__file__).resolve().parents[1] / "offchain"
        for kind, name in (
            (1, "commitment-blob.txt"),
            (2, "name-anchor.json"),
            (3, "hunt-subset.json"),
            (4, "payment-intent.json"),
        ):
            data = (root / name).read_bytes()
            self.assertIn(b"\r\n", data, name)
            self.assertNotIn(b"\n", data.replace(b"\r\n", b""), name)
            built = build_payload(kind, data)
            self.assertEqual(built[6:], hashlib.sha256(data).digest(), name)
            self.assertTrue(matches(built, data), name)


if __name__ == "__main__":
    unittest.main()
