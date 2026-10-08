# Logarithm-free upper-bound manuscript

**Source:** September 30, 2026; **author:** ZHOU JIAJUN. The manuscript's existing author, affiliation, contact information, and references are preserved unchanged.

For every integer $N\ge2^{42}$, the manuscript constructs a set $A\subset\mathbb Z_{\ge0}$ with exactly $N$ distinct frequencies such that $F_A(x)=\sum_{a\in A}\cos(ax)$ has at most $C N^{2/3}$ distinct zeros on $[0,2\pi)$. Thus it asserts $Z(N)=O(N^{2/3})$ with no logarithmic factor. The argument uses a multiscale random block construction and a small-band estimate.

- [Manuscript PDF](littlewood22_N23.pdf)
- [Self-contained LaTeX source](littlewood22_N23.tex)
- [Supplementary diagnostics and instructions](supplementary/README.md)
- [Verification scope](VERIFICATION.md)
- [SHA-256 file manifest](manifest.json)

## Build and reproduce

From this directory, with a standard LaTeX distribution containing the packages named in the source:

```text
pdflatex -interaction=nonstopmode -halt-on-error littlewood22_N23.tex
pdflatex -interaction=nonstopmode -halt-on-error littlewood22_N23.tex
```

No external bibliography, figure, or TeX input file is required. The included PDF is the preserved 10-page source-version build; PDF bytes from a new build may differ because of tool versions and timestamps.

From `supplementary/`, using Python's standard library, without the `-O` option:

```text
python verify_logfree.py
python check_multiscale_budget.py
```

The analytic proof draft passed internal independent AI-assisted review. External expert confirmation and full formal verification remain unfinished. Finite tests and floating-point diagnostics do not certify the continuous theorem. The separate partial Lean development is not included and leaves `MultiscaleWitnessBound` as an explicit unproved hypothesis.
