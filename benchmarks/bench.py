"""Exact benchmark tables for couplerfree-lab (Fraction arithmetic)."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from couplerfree_lab import (  # noqa: E402
    INFIDELITY_BOUND, census_coherence, census_survival, decoherence_error,
    equal_split_budget, error_per_ns, gates_per_second,
    gates_until_expected_one_error, phase_error_infidelity_interval,
    simultaneous_zero_detuning, survival, timing_jitter_tolerance_ns_interval,
    wiring_saved_fraction, zz_rate_mhz,
)


def main():
    print("== 1. Headline boundary: infidelity < 1/10000 in 47.5 ns ==")
    print(f"error/ns < {error_per_ns()} = {float(error_per_ns()):.3e}")
    print(f"throughput = {gates_per_second()} ~ "
          f"{float(gates_per_second()) / 1e6:.2f}M CZ/s")
    n, us = gates_until_expected_one_error()
    print(f"expected one error after {n} gates = {us} us of gate time")
    print(f"ZZ rate for pi phase = {zz_rate_mhz()} MHz "
          f"~ {float(zz_rate_mhz()):.3f} MHz")

    print("\n== 2. Survival (1-e)^N at e = 1/10000 ==")
    for n in (10, 100, 1000, 5000, 10_000, 20_000):
        print(f"N={n:>6}  {float(survival(n)):.6f}")
    print("census max N by threshold:", census_survival())

    print("\n== 3. The switched-off term: toy decoherence t/T_coh ==")
    for t in (10, 50, 100, 200, 300, 475, 500, 1000):
        e = decoherence_error(t)
        print(f"T_coh={t:>5} us  err={float(e):.6f}  "
              f"= {float(e / INFIDELITY_BOUND):.2f}x budget")
    print("census (<=budget, <=half, total):", census_coherence())

    print("\n== 4. Equal split of the 1/10000 budget ==")
    for k in (1, 2, 3, 4, 5, 10):
        print(f"k={k:>2}  each < {equal_split_budget(k)} "
              f"= {float(equal_split_budget(k)):.1e}")

    print("\n== 5. CZ phase-error tolerance ==")
    for d in (Fraction(1, 100), Fraction(258, 10_000),
              Fraction(259, 10_000), Fraction(5, 100)):
        lo, hi = phase_error_infidelity_interval(d)
        print(f"delta={float(d):.4f} rad  infidelity in "
              f"[{float(lo):.3e}, {float(hi):.3e}]")
    lo, hi = timing_jitter_tolerance_ns_interval()
    print(f"timing jitter tolerance ~ [{float(lo):.4f}, {float(hi):.4f}] ns")

    print("\n== 6. Wiring saved by removing coupler lines (toy grid) ==")
    for n in (2, 5, 10, 20, 50):
        f = wiring_saved_fraction(n)
        print(f"{n}x{n} grid  saved {f} = {float(f) * 100:.2f}% of lines")

    print("\n== 7. Simultaneous zero: |XY| linear vs |ZZ| quadratic ==")
    for x in (Fraction(1, 2), Fraction(1, 10), Fraction(1, 100),
              Fraction(1, 1000)):
        xy, zz = simultaneous_zero_detuning(x)
        print(f"x={float(x):.3f}  |XY|={float(xy):.4f}  |ZZ|={float(zz):.6f}")


if __name__ == "__main__":
    main()
