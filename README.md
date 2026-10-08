# Littlewood's Problem 22: research manuscripts

This repository publishes internally reviewed research drafts. Independent expert review, complete formal verification, and a complete priority check remain unfinished. These drafts do not determine the asymptotic order sought in Littlewood's Problem 22.

For a finite set $A\subset\mathbb Z_{\ge0}$, write $F_A(x)=\sum_{a\in A}\cos(ax)$. Let $Z(F_A)$ count distinct real zeros on $[0,2\pi)$, and define $Z(N)=\min_{|A|=N}Z(F_A)$. Sign changes are counted separately and never with multiplicity.

## Upper-bound manuscript

The September 30, 2026 manuscript by **ZHOU JIAJUN** presents a logarithm-free analytic proof draft of

$$Z(N)\le C N^{2/3}$$

for every sufficiently large $N$; its stated construction applies to every integer $N\ge2^{42}$ and uses exactly $N$ distinct nonnegative integer frequencies.

- [Upper-bound package and verification scope](upper-bound/README.md)
- [Manuscript PDF](upper-bound/littlewood22_N23.pdf) · [LaTeX source](upper-bound/littlewood22_N23.tex)

The analytic argument underwent internal independent AI-assisted review. The included finite computations are diagnostics and do not prove the continuous theorem. A separate partial Lean development retains the multiscale witness as an unproved hypothesis and is not included in this release.

## Historical files

The root-level `littlewood22_manuscript.tex/.pdf`, `verify_textbook_proof.py`, and `littlewood22_lower_bound_roadmap_2026-08-27.md` remain as historical artifacts. The older manuscript has a logarithmic factor and is superseded by the upper-bound package. Consult the dated manuscripts and their references for the literature used in the arguments; this repository makes no independently established priority claim.

中文说明：本次公开的是经过内部审查的研究稿，外部专家核验及完整形式化验证尚未完成。当前上界稿已去掉对数因子；历史稿件保留供追溯。
