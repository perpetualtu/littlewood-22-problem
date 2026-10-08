# Lower-bound research drafts and certificates

This package preserves the lower-bound research drafts finalized on October 4, 2026. It contains an internally audited analytic proof draft, two extensions and auxiliary constraints, and an archived subclass result with its finite certificate.

For a finite set $A\subset\mathbb Z_{\ge0}$, $N=|A|\ge3$, and $F_A(x)=\sum_{a\in A}\cos(ax)$, the main manuscript asserts

$$s(F_A),\;Z(F_A)\ge c\left(\frac{\log\log(N+2)}{\log(2+\log\log(N+2))}\right)^2.$$

Here $s$ counts actual sign changes and $Z$ counts distinct zeros on $[0,2\pi)$; $c$ is absolute. This expression grows faster than a double logarithm and does not determine the full asymptotic order in Littlewood's Problem 22.

| Document | Scope | Files |
|:--|:--|:--|
| Main universal bound, 7 pages | Every nonnegative integer frequency set with $N\ge3$ | [PDF](universal_superloglog_lower_bound.pdf) · [TeX](universal_superloglog_lower_bound.tex) |
| Fixed integer alphabet, 5 pages | Uses $\lvert F(0)\rvert$ as parameter, constants depending on the fixed coefficient bound $H$ | [PDF](fixed_integer_alphabet_extension.pdf) · [TeX](fixed_integer_alphabet_extension.tex) |
| Finite positivity constraints, 4 pages | Auxiliary angle and quotient constraints; no additional universal $N$-only improvement | [PDF](finite_positivity_constraints.pdf) · [TeX](finite_positivity_constraints.tex) |
| Archived integer stability draft, 8 pages | At most two missing positive frequencies in an initial segment | [PDF](integer_stability_positive_companions.pdf) · [TeX](integer_stability_positive_companions.tex) |

The fixed-alphabet extension proves the asserted relation

$$\log\log(|F(0)|+3)\le C_H\sqrt{s(F)+1}\log(s(F)+2).$$

It relies on lemmas in the main manuscript. For signed coefficients, $|F(0)|$ cannot be replaced by the number of nonzero frequencies without an additional argument.

The archived integer stability draft asserts $s(F_A),Z(F_A)\ge c\sqrt{M/\log(M+2)}$ for $M\ge4$ when at most two frequencies in $\{1,\ldots,M\}$ are missing. Arbitrary higher binary frequencies and the optional zero frequency are allowed. Its original research-draft date label is preserved. This is a subclass result, not a new bound for every set of size $N$.

## Dependencies and reproduction

All four TeX files compile individually, with their bibliographies in the source and no external figures or TeX inputs. Their mathematical dependencies and project citations remain as stated in the manuscripts. In particular, the fixed-alphabet draft uses the main manuscript; the finite positivity draft cites the included [positive-proxy note](sign_route/positive_proxy_mass_rank_bridge.md); and the archived subclass draft uses the included two-hole certificate.

For any manuscript, replace `NAME` with its filename stem and run twice:

```text
pdflatex -interaction=nonstopmode -halt-on-error NAME.tex
pdflatex -interaction=nonstopmode -halt-on-error NAME.tex
```

To reproduce the archived subclass certificate, use Python with NumPy, without Python's `-O` option. From `binary_idempotent_route/`:

```text
python two_hole_l1_certificate.py
```

The script writes `two_hole_l1_certificate.json`. It uses exact rational calculations and enclosing integer cosine tables for the certificate; optional displayed decimal summaries are not the certificates. The recorded output certifies 645 finite cases. The reduced case $(h,j,\gamma)=(1,2,1/2)$ is excluded from this certificate and treated separately by the analytic argument in the manuscript.

See [VERIFICATION.md](VERIFICATION.md) for review boundaries and [manifest.json](manifest.json) for the SHA-256 checksums of this package.

The drafts passed internal AI-assisted mathematical reviews. Independent expert review, formal verification, and a complete priority check remain unfinished. No established priority or complete solution of Littlewood's Problem 22 is claimed.
