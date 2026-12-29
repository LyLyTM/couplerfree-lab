"""Exact toy models around arXiv:2612.41267 headline numbers.

Headline (abstract only): a tunable coupling scheme with a control-free
coupler for two-qubit gates on a superconducting platform; mutual-
inductance coupling tuned by qubit frequency instead of coupler
frequency, removing the coupler control line; at the decoupling point
XY coupling and residual ZZ interaction vanish simultaneously; the
simulated controlled-Z gate reaches fidelity exceeding 99.99% within
47.5 ns in the absence of decoherence.

Everything here is exact rational arithmetic (Fraction) plus rational
enclosures of pi.  No device, pulse, simulation or measurement from
the paper is reproduced.  The two qualifiers -- simulated, and no
decoherence -- are load-bearing and modelled explicitly below.
"""
from fractions import Fraction

# Headline boundary values.  Fidelity EXCEEDS 99.99%, so the infidelity
# is strictly below 1/10000; 1/10000 is the certified worst case.
INFIDELITY_BOUND = Fraction(1, 10_000)
GATE_NS = Fraction(95, 2)  # 47.5 ns

# pi = 3.14159265358979... so this enclosure is strict.
PI_LO = Fraction(3141592, 1_000_000)
PI_HI = Fraction(3141593, 1_000_000)


def error_per_ns():
    """Worst-case infidelity spread linearly over the gate: < 1/475000
    per ns.  A rate bound, not a claim that error accrues linearly."""
    return INFIDELITY_BOUND / GATE_NS


def gates_per_second():
    """Back-to-back CZ throughput at 47.5 ns: 400000000/19 per second."""
    return Fraction(10**9) / GATE_NS


def gates_until_expected_one_error():
    """At the boundary infidelity, 10000 gates carry one expected error
    and take exactly 475 us of gate time."""
    return 1 / INFIDELITY_BOUND, GATE_NS / INFIDELITY_BOUND / 1000


def survival(n_gates, infidelity=INFIDELITY_BOUND):
    """Exact (1-e)^N: probability of no error in N independent gates at
    per-gate infidelity e (independence is a toy assumption)."""
    e = Fraction(infidelity)
    return (1 - e) ** n_gates


def decoherence_error(t_coh_us, gate_ns=GATE_NS):
    """Toy linear decoherence error t_gate / T_coh (first order in
    t/T_coh; the abstract's fidelity excludes this term entirely)."""
    return Fraction(gate_ns) / (Fraction(t_coh_us) * 1000)


def breakeven_coherence_us():
    """T_coh at which toy decoherence error alone equals the whole
    1/10000 budget: exactly 475 us.  Below it, decoherence -- the term
    the headline switches off -- dominates the budget."""
    return GATE_NS / INFIDELITY_BOUND / 1000


def equal_split_budget(k):
    """Per-contributor budget if k error sources share 1/10000 equally."""
    if k < 1:
        raise ValueError("k >= 1")
    return INFIDELITY_BOUND / k


def zz_rate_mhz(gate_ns=GATE_NS):
    """Conditional-phase rate for a CZ: phase pi in t means a ZZ rate
    zeta with 2*pi*zeta*t = pi, i.e. zeta = 1/(2t) = 200/19 MHz."""
    return Fraction(1000) / (2 * Fraction(gate_ns))


def phase_error_infidelity_interval(delta):
    """Average-gate infidelity of diag(1,1,1,e^{i delta}) vs ideal CZ:
    (3/10)(1 - cos delta), enclosed exactly via
    delta^2/2 - delta^4/24 <= 1 - cos delta <= delta^2/2."""
    d = Fraction(delta)
    lo = Fraction(3, 10) * (d * d / 2 - d**4 / 24)
    hi = Fraction(3, 10) * (d * d / 2)
    return lo, hi


def phase_tolerance_interval():
    """Enclosure of the phase error delta where (3/10)(1-cos delta)
    crosses 1/10000, returned as squared-delta bounds: the quadratic
    term gives delta^2 = 1/1500, the quartic correction shifts it by
    under 1/2000 relative.  Certified by evaluating the interval
    function at rational endpoints in the tests."""
    return Fraction(1, 1500), Fraction(1, 1499)


def timing_jitter_tolerance_ns_interval():
    """Gate-time error dt that produces the tolerated phase error:
    delta = pi * dt / t, so dt = t * delta / pi.  Enclosed with the
    pi enclosure and rational bounds 258/10000 < delta < 259/10000
    (certified in tests against phase_error_infidelity_interval)."""
    d_lo, d_hi = Fraction(258, 10_000), Fraction(259, 10_000)
    return GATE_NS * d_lo / PI_HI, GATE_NS * d_hi / PI_LO


def residual_zz_fraction_tolerance():
    """Residual ZZ at the decoupling point, as a fraction r of the
    on-rate, accrues phase pi*r over one gate time; the quadratic
    infidelity (3/20)(pi r)^2 stays under 1/10000 only for
    r < sqrt(1/1500)/pi ~ 0.00822.  Returns certified rational bounds
    on r^2: r^2 < 1/(1500 pi^2), enclosed by the pi enclosure."""
    return 1 / (1500 * PI_HI**2), 1 / (1500 * PI_LO**2)


def wiring_saved_fraction(n):
    """Toy wiring census: n x n qubit grid, 2 lines per qubit
    (control + readout) plus 1 coupler control line per grid edge
    (2n(n-1) edges).  Removing coupler lines saves this fraction of
    all lines.  Line counts are a toy model; the abstract only says
    the coupler control line is eliminated."""
    q = n * n
    edges = 2 * n * (n - 1)
    return Fraction(edges, 2 * q + edges)


def census_survival(thresholds=(Fraction(99, 100), Fraction(9, 10),
                                 Fraction(1, 2))):
    """Largest N (grid step 100, up to 20000) whose exact survival at
    the boundary infidelity still reaches each threshold."""
    out = {}
    for thr in thresholds:
        ok = [n for n in range(0, 20_001, 100) if survival(n) >= thr]
        out[thr] = max(ok) if ok else None
    return out


def census_coherence(t_grid_us=(10, 50, 100, 200, 300, 475, 500, 1000)):
    """How many coherence times in the grid keep toy decoherence error
    at or below the full 1/10000 budget (and below half of it)."""
    full = sum(1 for t in t_grid_us
               if decoherence_error(t) <= INFIDELITY_BOUND)
    half = sum(1 for t in t_grid_us
               if decoherence_error(t) <= INFIDELITY_BOUND / 2)
    return full, half, len(t_grid_us)


def simultaneous_zero_detuning(x):
    """Toy detuning model near the decoupling point x=0: XY coupling
    linear in x, residual ZZ quadratic in x (both vanish at x=0, as
    the abstract states, but with different slopes).  Returns
    (|XY|, |ZZ|) in units of their on-values at |x|=1.  One knob
    zeroing two quantities is the design claim; the exponents here
    are illustrative, not from the paper."""
    x = Fraction(x)
    return abs(x), x * x
