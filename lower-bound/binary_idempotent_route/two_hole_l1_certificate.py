"""Exact certificates for ||gamma-cos(hx)-cos(jx)||_1.

The certificate uses rational arithmetic and enclosing integer cosine tables;
floating-point values appear only as optional human-readable summaries.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import json
import numpy as np

R = 16
DEGREE = 2 * R
GRID = 16384
SCALE = 1 << 42
PI_LOWER = F(223, 71)  # Classical Archimedean lower bound for pi.
PI_UPPER = F(22, 7)
THRESHOLD = F(49, 50)


def chebyshev_polynomials(n):
    out = [[1], [0, 1]]
    for j in range(1, n):
        v = [0] * (j + 2)
        for k, a in enumerate(out[-1]):
            v[k + 1] += 2 * a
        for k, a in enumerate(out[-2]):
            v[k] -= a
        out.append(v)
    return out[: n + 1]


def moment_z(k):
    # Z=1-X-Y, X=2cos U, Y=2cos V; U,V independent uniform.
    # Only even powers of X,Y survive, so their minus signs cancel.
    return sum(
        factorial(k) // (factorial(a) * factorial(b) * factorial(k-a-b))
        * comb(a, a//2) * comb(b, b//2)
        for a in range(0, k+1, 2)
        for b in range(0, k-a+1, 2)
    )


def majorant_integral_bound():
    polynomials = chebyshev_polynomials(DEGREE)
    moments = [moment_z(k) for k in range(DEGREE + 1)]
    bracket = F(1) + F(1, 2*R + 1)
    for n in range(1, R + 1):
        et = sum(F(a * moments[k], 5**k)
                 for k, a in enumerate(polynomials[2*n]))
        bracket += F(2 * (-1)**(n+1), 4*n*n - 1) * et
    assert bracket > 0
    return 5 * bracket / PI_LOWER, bracket


def ceil_sqrt(n):
    r = isqrt(n)
    return r + (r*r != n)


def cosine_intervals(grid, scale):
    """Integer lo,hi with lo/scale <= cos(2pi*j/grid) <= hi/scale.

    Only exact half-angle identities and integer square roots are used.
    """
    assert grid & (grid - 1) == 0 and scale % 2 == 0
    lo, hi = [scale], [scale]
    old = 1
    while old < grid:
        size = 2 * old
        new_lo, new_hi = [0]*size, [0]*size
        for j in range(size//2 + 1):
            if j == 0:
                a = b = scale
            elif 2*j == size:
                a = b = -scale
            elif 4*j == size:
                a = b = 0
            else:
                # cos(2 theta) is the previous table at index j mod old.
                idx = j % old
                rad_lo = scale * (scale + lo[idx]) // 2
                rad_hi = scale * (scale + hi[idx]) // 2
                root_lo, root_hi = isqrt(rad_lo), ceil_sqrt(rad_hi)
                if 4*j < size:
                    a, b = root_lo, root_hi
                else:
                    a, b = -root_hi, -root_lo
            new_lo[j], new_hi[j] = a, b
            if j and 2*j != size:
                new_lo[size-j], new_hi[size-j] = a, b
        lo, hi, old = new_lo, new_hi, size
    return np.array(lo, dtype=np.int64), np.array(hi, dtype=np.int64)


def encode(x):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator),
            "decimal_for_display_only": float(x)}


def main():
    majorant, bracket = majorant_integral_bound()
    assert majorant < THRESHOLD
    lo, hi = cosine_intervals(GRID, SCALE)
    assert np.all(lo <= hi)
    indices = np.arange(GRID, dtype=np.int64)
    cases, excluded = [], []
    for j in range(2, DEGREE + 1):
        for h in range(1, j):
            if gcd(h, j) != 1:
                continue
            ih, ij = h*indices % GRID, j*indices % GRID
            for gamma_twice in (-1, 1):
                elo = gamma_twice * (SCALE//2) - hi[ih] - hi[ij]
                ehi = gamma_twice * (SCALE//2) - lo[ih] - lo[ij]
                sample_upper = np.maximum(np.abs(elo), np.abs(ehi))
                # 2.5*SCALE*GRID < 2**63, so the integer sum cannot overflow.
                assert 5*SCALE*GRID//2 < (1 << 63)
                sample_sum = int(sample_upper.sum(dtype=np.int64))
                bound = F(sample_sum, SCALE*GRID) + F(h+j, GRID)*PI_UPPER
                row = {"h": h, "j": j, "gamma_twice": gamma_twice,
                       "l1_upper": encode(bound)}
                if (h, j, gamma_twice) == (1, 2, 1):
                    excluded.append(row)
                else:
                    assert bound < THRESHOLD, row
                    cases.append(row)
    worst = max(cases, key=lambda x: F(int(x["l1_upper"]["numerator"]),
                                      int(x["l1_upper"]["denominator"])))
    result = {
        "claim": "L1 <= 49/50 except gamma=+1/2 and reduced pair (1,2)",
        "rigorous_arithmetic": "Fraction, int64 exact sums, integer square roots",
        "chebyshev_terms": R, "chebyshev_degree": DEGREE,
        "majorant_bracket": encode(bracket),
        "nonresonant_majorant_upper": encode(majorant),
        "grid": GRID, "scale": SCALE,
        "max_cosine_interval_width_scaled": int(np.max(hi-lo)),
        "finite_cases_certified": len(cases), "worst_finite_case": worst,
        "excluded_case": excluded, "all_cases": cases,
    }
    out = Path(__file__).with_suffix('.json')
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k != 'all_cases'},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
