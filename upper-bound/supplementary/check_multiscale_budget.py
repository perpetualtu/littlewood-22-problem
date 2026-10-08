#!/usr/bin/env python3
"""Finite parameter checks for the multiscale block construction.

Author: ZHOU JIAJUN
Manuscript: A logarithm-free upper bound for Littlewood's problem on zeros
of cosine polynomials.

For each tested integer m, J, q_j, the floor bounds, the frequency budget,
and the lower-bound decisions use exact integer arithmetic. The regression
suite includes dyadic cutoff boundaries and values below the manuscript's
sufficient threshold m >= 2**28; the latter may legitimately have q_j < 8.

Displayed decimal ratios, the middle-scale geometric factor, and the
general-beta examples are floating-point diagnostics only. The geometric
factor omits the Littlewood--Offord constant and is not a numerical bound
on the expected small-band measure. No total-measure constant is claimed.

These finite checks do not prove assertions for all m, the probabilistic
argument, or a theorem over a continuum. Python standard library only.
"""

from math import fsum, isqrt, sqrt


MANUSCRIPT_THRESHOLD = 1 << 28


def q_exact(m: int, j: int) -> int:
    """Return floor(m / (16 * 2**(3*j/2))) using integers only."""
    if j % 2 == 0:
        return m // (16 * (1 << (3 * j // 2)))
    # For odd j the denominator is B*sqrt(2).
    # floor(m/(B*sqrt(2))) = isqrt(m*m // (2*B*B)).
    B = 16 * (1 << ((3 * j - 1) // 2))
    return isqrt((m * m) // (2 * B * B))


def check_scale(m: int) -> dict:
    """Check one positive integer m; permit subthreshold diagnostic cases."""
    if not isinstance(m, int) or m < 1:
        raise ValueError("m must be a positive integer")
    J = isqrt(m).bit_length() - 1
    rows = []
    for j in range(J + 1):
        L = 1 << j
        q = q_exact(m, j)
        rows.append({"j": j, "L": L, "q": q, "Lq": L * q})
    budget = 4 * sum(r["Lq"] for r in rows)
    last_length = 1 << J
    # Squaring is equivalent here because all quantities are nonnegative.
    return {
        "m": m, "J": J, "rows": rows, "budget": budget,
        "cutoff_ok": last_length**2 <= m < 4 * last_length**2,
        "floor_ok": all(256 * r["q"]**2 * r["L"]**3 <= m * m
                        < 256 * (r["q"] + 1)**2 * r["L"]**3
                        for r in rows),
        "q_min": min(r["q"] for r in rows), "q0": rows[0]["q"],
        "budget_ok": budget < m,
        "q_ge_8": all(r["q"] >= 8 for r in rows),
        "q_ge_lb": all(1024 * r["q"]**2 * r["L"]**3 >= m * m
                       for r in rows),
        # Only display quantities below this line use floating point.
        "budget_ratio_approx": budget / m,
        "middle_geometric_factor_approx":
            sqrt(2) * fsum(2.0 ** (-j / 4) for j in range(J + 1)),
    }


def run_regressions() -> dict:
    """Assert exact identities and inequalities on a finite boundary suite."""
    cases = {1, 2, 3, 15, 16, 17, 1 << 27}
    cutoff_cases = []
    for k in (1, 2, 3, 12, 13, 14, 15, 29, 30, 31, 50, 100, 256, 512):
        for offset in (-1, 0, 1):
            m = (1 << (2 * k)) + offset
            expected_J = k - 1 if offset == -1 else k
            cutoff_cases.append((m, expected_J))
            cases.add(m)
    for exponent in (24, 26, 28):
        cases.update((1 << exponent) + offset for offset in range(-32, 33))

    # The q_13 = 8 transition occurs below 2**28. Check either side
    # exactly, without suggesting that 2**28 is a necessary threshold.
    q8_transition = 1 + isqrt(256 * 8**2 * (1 << 13)**3 - 1)
    cases.update((q8_transition - 1, q8_transition, q8_transition + 1))

    scales_checked = 0
    for m in sorted(cases):
        result = check_scale(m)
        assert result["cutoff_ok"], ("cutoff", m)
        assert result["floor_ok"], ("floor", m)
        assert result["budget_ok"], ("budget", m)
        if m >= MANUSCRIPT_THRESHOLD:
            assert result["q_ge_8"], ("q >= 8", m)
            assert result["q_ge_lb"], ("q lower bound", m)
        scales_checked += len(result["rows"])

    for m, expected_J in cutoff_cases:
        assert check_scale(m)["J"] == expected_J, (m, expected_J)
    # Named regressions for the previously rounded cutoff and for valid
    # demonstrations that deliberately lie below the proof's threshold.
    assert check_scale((1 << 60) - 1)["J"] == 29
    assert check_scale(1 << 24)["q_min"] == 4
    assert check_scale(1 << 26)["q_min"] == 5
    assert check_scale(1 << 27)["q_min"] == 11
    assert check_scale(1 << 28)["q_min"] == 8
    assert check_scale(q8_transition - 1)["q_min"] == 7
    assert check_scale(q8_transition)["q_min"] == 8
    return {"m_cases": len(cases), "scale_cases": scales_checked,
            "cutoff_cases": len(cutoff_cases), "largest_m_bits": max(cases).bit_length()}


def beta_feasible_approx(beta: float, c_beta: float) -> bool:
    """Floating-point illustration only; not an exact feasibility test."""
    return 4 * c_beta / (1 - 2 ** (1 - beta)) < 1.0


def main() -> None:
    tests = run_regressions()
    print("Exact integer regressions passed:")
    print(f"  {tests['m_cases']} values of m, {tests['scale_cases']} scales; "
          f"{tests['cutoff_cases']} cutoff cases 2^(2k) + (-1, 0, 1).")
    print(f"  Largest tested m: {tests['largest_m_bits']} bits.")
    print("  Regression: m = 2^60 - 1 gives J = 29.")
    print("  Finite tests only; not a proof for all m or of the continuum theorem.\n")

    print("Main parameters: beta = 3/2, c = 1/16")
    print("Exact decisions; decimal displays below are approximations.")
    print(f"  Analytic budget-limit expression (4/16)/(1-2^(-1/2)) "
          f"is approximately {4 / 16 / (1 - 2 ** -0.5):.6f}.\n")
    for e in (24, 26, 28, 32, 40, 60, 100):
        r = check_scale(1 << e)
        scope = "within manuscript range" if (1 << e) >= MANUSCRIPT_THRESHOLD else "below manuscript range"
        print(f"m = 2^{e} ({scope})")
        print(f"  J = {r['J']}, q_min = {r['q_min']}, q_0 = {r['q0']}")
        print(f"  T_(J+1)/m approx. {r['budget_ratio_approx']:.6f}; "
              f"exact budget < m: {r['budget_ok']}")
        print(f"  q_j >= 8: {r['q_ge_8']}; exact lower bound "
              f"q_j >= m/(32 L_j^(3/2)): {r['q_ge_lb']}")
        print(f"  Middle geometric factor approx. "
              f"{r['middle_geometric_factor_approx']:.3f} (LO constant omitted).")
    print("\nValues below 2^28 may have q_min < 8; this is expected.")
    print("The manuscript uses 2^28 as a sufficient threshold, not a necessary one.")
    print("The geometric factor is not a numerical small-band measure bound.\n")

    print("General-beta examples: floating-point diagnostics, not exact certification")
    for beta, c in [(1.5, 1 / 16), (1.5, 0.5), (1.25, 0.2), (1.9, 0.2)]:
        bound = (1 - 2 ** (1 - beta)) / 4
        print(f"  beta = {beta:<4} c_beta = {c:<7} threshold approx. {bound:.4f}"
              f"; budget ratio approx. {4 * c / (1 - 2 ** (1 - beta)):.4f}"
              f"; numerical comparison: {beta_feasible_approx(beta, c)}")
    print("For beta = 5/4, the same infinite-series budget estimate with c = 1/16")
    print(f"has factor approximately {4 / 16 / (1 - 2 ** -0.25):.4f}. "
          "It cannot establish a budget below m;")
    print("the manuscript's remark therefore chooses a beta-dependent constant.")


if __name__ == "__main__":
    main()

