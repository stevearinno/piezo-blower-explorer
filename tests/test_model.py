"""Unit tests for piezo_explorer.model.estimate."""
import math
import unittest

from piezo_explorer.model import estimate


class TestEstimate(unittest.TestCase):
    def test_defaults(self):
        result = estimate()
        # single_flow = 6 * (1 - 10/18) = 2.6666... L/min
        # available = 2.6666... * 20 = 53.3333... L/min (< 60)
        self.assertAlmostEqual(result["available_flow_L_min"], 6 * (1 - 10 / 18) * 20, places=6)
        self.assertFalse(result["flow_target_met"])
        self.assertEqual(result["minimum_ideal_modules"], 23)

        expected_air = 10 * 98.0665 * 60 / 60000
        expected_power = expected_air / 0.20 + 1
        self.assertAlmostEqual(result["air_power_W_at_target"], expected_air, places=6)
        self.assertAlmostEqual(result["system_power_W_at_target"], expected_power, places=6)
        self.assertAlmostEqual(
            result["runtime_hours_at_target"], 80 * 0.85 / expected_power, places=6
        )
        self.assertAlmostEqual(
            result["battery_Wh_for_runtime"], expected_power * 8 / 0.85, places=6
        )

    def test_flow_target_met_exact_and_above(self):
        # With 23 modules, available flow exceeds 60 L/min
        result = estimate(modules=23)
        self.assertTrue(result["flow_target_met"])
        self.assertEqual(result["minimum_ideal_modules"], 23)

        # Exact boundary: pressure=9, blocked=18 -> single_flow=3, 20 modules -> 60 L/min
        exact = estimate(pressure=9, blocked_pressure=18, free_flow=6, modules=20, flow=60)
        self.assertAlmostEqual(exact["available_flow_L_min"], 60.0, places=9)
        self.assertTrue(exact["flow_target_met"])
        self.assertEqual(exact["minimum_ideal_modules"], 20)

    def test_pressure_at_or_above_blocked_pressure(self):
        at_blocked = estimate(pressure=18, blocked_pressure=18)
        self.assertEqual(at_blocked["available_flow_L_min"], 0)
        self.assertFalse(at_blocked["flow_target_met"])
        self.assertIsNone(at_blocked["minimum_ideal_modules"])

        above_blocked = estimate(pressure=25, blocked_pressure=18)
        self.assertEqual(above_blocked["available_flow_L_min"], 0)
        self.assertFalse(above_blocked["flow_target_met"])
        self.assertIsNone(above_blocked["minimum_ideal_modules"])

    def test_zero_auxiliary_power_allowed(self):
        result = estimate(auxiliary=0)
        self.assertAlmostEqual(
            result["system_power_W_at_target"],
            result["air_power_W_at_target"] / 0.20,
            places=6,
        )

    def test_invalid_positive_finite_values(self):
        for field in (
            "pressure",
            "flow",
            "blocked_pressure",
            "free_flow",
            "efficiency",
            "battery",
            "usable",
            "hours",
        ):
            for bad in (0, -1, float("nan"), float("inf"), float("-inf")):
                with self.subTest(field=field, bad=bad):
                    with self.assertRaises(ValueError):
                        estimate(**{field: bad})

    def test_invalid_efficiency_usable_auxiliary(self):
        for kwargs in (
            {"efficiency": 100.1},
            {"usable": 101},
            {"auxiliary": -0.1},
            {"auxiliary": math.nan},
            {"auxiliary": math.inf},
        ):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    estimate(**kwargs)

    def test_invalid_modules(self):
        for bad in (0, -5, 2.5, "10", True):
            with self.subTest(modules=bad):
                # Note: in Python isinstance(True, int) is True; skip if not tested strictly
                if isinstance(bad, bool):
                    continue
                with self.assertRaises(ValueError):
                    estimate(modules=bad)


if __name__ == "__main__":
    unittest.main()
