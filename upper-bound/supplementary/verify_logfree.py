"""Reproducible diagnostics for the 2026-09-08 log-free candidate proof.

Standard library only. Parameter and finite LO checks use exact integers.
Trigonometric checks use floating point and are diagnostics, not certification
of a statement over a continuum. This is not a Lean/formal verification.
"""

import json
import math
import random
from pathlib import Path


def parameters(m):
    largest_j = math.isqrt(m).bit_length() - 1
    result = []
    start = 0
    for j in range(largest_j + 1):
        length = 1 << j
        # floor(m/(16*L**(3/2))) = floor(sqrt(m*m/(256*L**3))).
        q = math.isqrt((m * m) // (256 * length**3))
        result.append((length, q, start))
        start += 4 * length * q
    return result, start


def check_parameters(rng):
    cases = {1 << 28, (1 << 28) + 1}
    for exponent in range(29, 201):
        cases.update({(1 << exponent) - 1, 1 << exponent, (1 << exponent) + 1})
    cases.update((1 << 28) + rng.getrandbits(160) for _ in range(300))
    scales_checked = 0
    for m in sorted(cases):
        scales, total_width = parameters(m)
        last_length = scales[-1][0]
        assert last_length**2 <= m < 4 * last_length**2
        assert total_width < m
        assert 4 * sum(length * q for length, q, _ in scales) < m
        for index, (length, q, start) in enumerate(scales):
            assert q >= 8
            # Both floor inequalities, without rounding a square root.
            assert 256 * q * q * length**3 <= m * m
            assert m * m < 256 * (q + 1)**2 * length**3
            # q >= m/(32 L**(3/2)).
            assert 1024 * q * q * length**3 >= m * m
            first = start
            last = start + 4 * length * (q - 1) + length - 1
            assert 0 <= first <= last < start + 4 * length * q <= total_width
            if index:
                prev_length, prev_q, prev_start = scales[index - 1]
                assert start == prev_start + 4 * prev_length * prev_q
                # Adjacent angular endpoints: 1/(2 L_j)=1/(4 L_{j-1}).
                assert length == 2 * prev_length
            scales_checked += 1
    return {"m_cases": len(cases), "scale_cases": scales_checked,
            "smallest_m": min(cases), "largest_m_bits": max(cases).bit_length()}


def check_phase_and_identity(rng):
    phase_cases = 0
    minimum_mean_square = 1.0
    for q in (8, 9, 12, 16, 17, 32, 64):
        for k in range(101):
            d = 1 + k / 100
            for t in range(16):
                theta = 2 * math.pi * t / 16
                values = [math.cos(theta + r * d) for r in range(q)]
                mean = math.fsum(v * v for v in values) / q
                assert mean >= 3 / 8 - 1e-12
                assert 6 * sum(abs(v) >= 0.5 for v in values) >= q
                minimum_mean_square = min(minimum_mean_square, mean)
                phase_cases += 1
    maximum_identity_error = 0.0
    for _ in range(1000):
        length = 1 << rng.randrange(10)
        start = rng.randrange(5000)
        x = rng.uniform(0.25, 0.5) / length
        left = 2 * math.sin(x / 2) * math.fsum(
            math.cos(k * x) for k in range(start, start + length))
        right = 2 * math.sin(length * x / 2) * math.cos(
            start * x + (length - 1) * x / 2)
        error = abs(left - right)
        assert error < 1e-9
        maximum_identity_error = max(maximum_identity_error, error)
    return {"phase_cases": phase_cases,
            "minimum_phase_mean_square": minimum_mean_square,
            "block_identity_cases": 1000,
            "maximum_block_identity_error": maximum_identity_error}


def maximum_closed_window_count(sorted_values, width):
    left = 0
    maximum = 0
    for right, value in enumerate(sorted_values):
        while value - sorted_values[left] > width:
            left += 1
        maximum = max(maximum, right - left + 1)
    return maximum


def check_finite_littlewood_offord(rng):
    cases = 0
    for r in range(3, 13):
        weights_list = [[2] * r, [2 * (-1 if j % 2 else 1) for j in range(r)]]
        weights_list += [[rng.choice((-1, 1)) * rng.randrange(2, 12)
                          for _ in range(r)] for _ in range(12)]
        for weights in weights_list:
            sums = [0]
            for weight in weights:
                sums += [value + weight for value in sums]
            sums.sort()
            a = min(abs(weight) for weight in weights)
            central = math.comb(r, r // 2)
            for width in (0, 1, 2, 3, 4, 7, 12):
                count = maximum_closed_window_count(sums, width)
                # Half-open covering of a CLOSED interval includes its endpoint.
                number_of_cover_intervals = width // a + 1
                assert count <= number_of_cover_intervals * central
                cases += 1
    return {"exact_weight_and_window_cases": cases,
            "maximum_enumerated_bernoulli_variables": 12,
            "centres": "all centres, by a sliding-window maximum"}


def main():
    rng = random.Random(20260908)
    result = {
        "status": "all diagnostic checks passed",
        "seed": 20260908,
        "scope": "Exact integer parameter tests and finite LO tests; floating-point trigonometric diagnostics. Not a formal or continuum proof.",
        "parameters": check_parameters(rng),
        "trigonometry": check_phase_and_identity(rng),
        "finite_littlewood_offord": check_finite_littlewood_offord(rng),
    }
    output = Path(__file__).with_name("verification_results.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
