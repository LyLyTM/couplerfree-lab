import unittest
from fractions import Fraction

from couplerfree_lab import (
    GATE_NS, INFIDELITY_BOUND, breakeven_coherence_us, census_coherence,
    census_survival, decoherence_error, equal_split_budget, error_per_ns,
    gates_per_second, gates_until_expected_one_error,
    phase_error_infidelity_interval, phase_tolerance_interval,
    residual_zz_fraction_tolerance, simultaneous_zero_detuning, survival,
    timing_jitter_tolerance_ns_interval, wiring_saved_fraction, zz_rate_mhz,
)


class TestHeadlineArithmetic(unittest.TestCase):
    def test_error_per_ns(self):
        self.assertEqual(error_per_ns(), Fraction(1, 475_000))

    def test_throughput(self):
        self.assertEqual(gates_per_second(), Fraction(400_000_000, 19))
        self.assertGreater(gates_per_second(), 21_000_000)

    def test_expected_one_error(self):
        n, us = gates_until_expected_one_error()
        self.assertEqual(n, 10_000)
        self.assertEqual(us, 475)

    def test_zz_rate(self):
        self.assertEqual(zz_rate_mhz(), Fraction(200, 19))
        # Halving the gate time doubles the required ZZ rate.
        self.assertEqual(zz_rate_mhz(GATE_NS / 2), 2 * zz_rate_mhz())


class TestSurvival(unittest.TestCase):
    def test_exact_values(self):
        self.assertEqual(survival(0), 1)
        self.assertAlmostEqual(float(survival(100)), 0.990049, places=6)
        self.assertAlmostEqual(float(survival(1000)), 0.904833, places=6)
        self.assertAlmostEqual(float(survival(10_000)), 0.367861, places=6)

    def test_census(self):
        c = census_survival()
        self.assertEqual(c[Fraction(99, 100)], 100)
        self.assertEqual(c[Fraction(9, 10)], 1000)
        self.assertEqual(c[Fraction(1, 2)], 6900)


class TestDecoherenceCaveat(unittest.TestCase):
    def test_breakeven(self):
        self.assertEqual(breakeven_coherence_us(), 475)
        self.assertEqual(decoherence_error(475), INFIDELITY_BOUND)

    def test_typical_coherence_dominates(self):
        # At T_coh = 100 us the switched-off term is 4.75x the budget.
        self.assertEqual(decoherence_error(100) / INFIDELITY_BOUND,
                         Fraction(19, 4))
        self.assertEqual(decoherence_error(10) / INFIDELITY_BOUND,
                         Fraction(95, 2))

    def test_census(self):
        full, half, total = census_coherence()
        self.assertEqual((full, half, total), (3, 1, 8))


class TestBudgetsAndPhase(unittest.TestCase):
    def test_equal_split(self):
        self.assertEqual(equal_split_budget(4), Fraction(1, 40_000))
        self.assertEqual(4 * equal_split_budget(4), INFIDELITY_BOUND)

    def test_phase_interval_brackets_crossing(self):
        lo_sq, hi_sq = phase_tolerance_interval()
        # delta = 258/10000 is inside tolerance, 259/10000 is outside,
        # certified by the exact interval function.
        self.assertLess(phase_error_infidelity_interval(
            Fraction(258, 10_000))[1], INFIDELITY_BOUND)
        self.assertGreater(phase_error_infidelity_interval(
            Fraction(259, 10_000))[0], INFIDELITY_BOUND)
        self.assertLess(Fraction(258, 10_000) ** 2, lo_sq)
        self.assertGreater(Fraction(259, 10_000) ** 2, hi_sq)

    def test_timing_jitter(self):
        lo, hi = timing_jitter_tolerance_ns_interval()
        self.assertLess(lo, Fraction(3905, 10_000))
        self.assertGreater(hi, Fraction(3905, 10_000))
        self.assertLess(hi - lo, Fraction(2, 100))

    def test_residual_zz_tolerance(self):
        lo, hi = residual_zz_fraction_tolerance()
        # r < ~0.00822, i.e. residual ZZ under 0.83% of the on-rate.
        self.assertGreater(lo, Fraction(82, 10_000) ** 2)
        self.assertGreater(hi, Fraction(82, 10_000) ** 2)
        self.assertLess(hi, Fraction(83, 10_000) ** 2)


class TestWiringAndDetuning(unittest.TestCase):
    def test_wiring_saved(self):
        self.assertEqual(wiring_saved_fraction(2), Fraction(1, 3))
        self.assertEqual(wiring_saved_fraction(10), Fraction(9, 19))
        self.assertEqual(wiring_saved_fraction(50), Fraction(49, 99))
        # Approaches 1/2 from below as the grid grows.
        self.assertLess(wiring_saved_fraction(50), Fraction(1, 2))

    def test_simultaneous_zero(self):
        self.assertEqual(simultaneous_zero_detuning(0), (0, 0))
        xy, zz = simultaneous_zero_detuning(Fraction(1, 10))
        self.assertEqual((xy, zz), (Fraction(1, 10), Fraction(1, 100)))
        # ZZ (quadratic) is suppressed faster than XY (linear) nearby.
        self.assertLess(zz, xy)


if __name__ == "__main__":
    unittest.main()
