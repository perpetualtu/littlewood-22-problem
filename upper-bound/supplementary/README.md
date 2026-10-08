# Supplementary material

Manuscript: *A logarithm-free upper bound for Littlewood's problem on zeros
of cosine polynomials* (ZHOU JIAJUN).

This folder contains the diagnostic material referred to by the manuscript's
**Code availability** declaration, an additional independent parameter check,
with a description of a separate partial Lean formalization that is not included in this release.

## Contents

| File | Role |
|:--|:--|
| `verify_logfree.py` | Parameter, trigonometric and finite Littlewood--Offord diagnostics referred to by the declaration |
| `verification_results.json` | Recorded output of `verify_logfree.py`, seed `20260908` |
| `check_multiscale_budget.py` | Independent exact integer checks on finitely many Section 3 parameter choices, with separate floating-point illustrations |

This release contains the two Python scripts, the recorded JSON results, and this README. No ancillary ZIP or Lean archive is included.

## How to run

Both scripts use the Python standard library only, without NumPy, SciPy or
other external packages. Run them normally, without Python's `-O` option,
because the diagnostic checks use assertions.

```text
python verify_logfree.py            # writes verification_results.json
python check_multiscale_budget.py   # runs regressions and prints a report
```

The main verification script uses the fixed seed `20260908`. Its exact
integer and finite-enumeration results are reproducible; last-bit differences
in floating-point output can depend on the Python version or platform.

## What `verify_logfree.py` checks

The included results record contains:

1. **Integer parameters:** 818 tested values of `m` and 53,790 tested scales,
   including dyadic boundaries and 300 seeded 160-bit cases. Cutoff, floor,
   lower-bound and frequency-budget assertions use exact integers.
2. **Trigonometry:** 11,312 phase-energy cases and 1,000 block-identity cases.
   These use floating point and tolerances. The recorded maximum residual
   for the block identity is about `4.98e-14`; it is a diagnostic observation,
   not an exact identity certificate.
3. **Finite Littlewood--Offord instances:** 980 exact-weight, exact-window
   cases with at most 12 Bernoulli variables. A sliding window checks the
   maximum over all centres for each enumerated instance.

These are finite tests. They do not establish the corresponding assertions
for all parameter values, all weights, or all real angles.

## What `check_multiscale_budget.py` adds

For each tested positive integer `m`, the script computes

```text
J = isqrt(m).bit_length() - 1
q_j = floor(m / (16 L_j^(3/2))),  L_j = 2^j
```

using integer arithmetic. It checks the cutoff and both floor inequalities
without rounding square roots:

```text
L_J^2 <= m < 4 L_J^2
256 q_j^2 L_j^3 <= m^2 < 256 (q_j + 1)^2 L_j^3
```

The budget assertion `4 sum_j L_j q_j < m` is exact. In the manuscript's
range `m >= 2^28`, the script also asserts `q_j >= 8` and checks the lower
bound by its equivalent integer inequality

```text
1024 q_j^2 L_j^3 >= m^2.
```

Regressions include `2^(2k) - 1`, `2^(2k)` and `2^(2k) + 1`, up to `k = 512`,
dense boundary samples around `2^24`, `2^26` and `2^28`, and the transition
at which `q_13` first equals 8. In particular, `m = 2^60 - 1` must give
`J = 29`. The below-threshold examples `m = 2^24` and `2^26` have minimum
block counts 4 and 5; these are expected outcomes, not failed tests. The
paper's `2^28` threshold is sufficient and is not asserted to be necessary.

The report separately displays **floating-point illustrations**:

- decimal frequency-budget ratios and the infinite geometric-series factor;
- the middle-scale geometric factor `sqrt(2) sum_j 2^(-j/4)`, which omits
  the Littlewood--Offord constant and is **not** a numerical bound on
  `E|E(g)|`;
- approximate thresholds, ratios and comparisons for selected general-`beta`
  examples. These are not exact feasibility certificates, especially near
  equality.

The report makes no numerical claim for the total contribution of all three
angular regions. The analytic bounds and summability arguments are supplied
by the manuscript, not established by these finite computations.

## Separate partial Lean development (not included)

The project also preserves an archived partial Lean 4 development outside this release. Its stated scope is a
conditional reduction:

```text
candidateUpperBound_of_multiscaleWitness :
  MultiscaleWitnessBound -> CandidateUpperBound
```

The multiscale witness interface `MultiscaleWitnessBound` is an explicit
hypothesis, not a proved theorem in that development. It packages the
small-band estimate of **Proposition 1** with the required parameter choice.
Thus the Lean material does not formally verify Proposition 1 or the main
theorem. The manuscript's analytic proof remains the argument for those
claims; the archive is infrastructure for further formalization.

## Scope

Exact arithmetic certifies the stated integer comparisons **only for the
tested instances**. Finite enumeration verifies only the enumerated
Littlewood--Offord instances. Floating-point trigonometric checks and
decimal illustrations are diagnostics, not exact certificates. None of
these scripts proves the universal statements or the continuous theorem,
and the partial Lean development does not fill that role.
