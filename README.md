# Littlewood's Problem 22: upper and lower research manuscripts

This repository publishes internally reviewed research drafts in separate upper- and lower-bound packages. Independent expert review, complete formal verification, and a complete priority check remain unfinished. These drafts do not determine the asymptotic order sought in Littlewood's Problem 22.

For a finite set $A\subset\mathbb Z_{\ge0}$, write $F_A(x)=\sum_{a\in A}\cos(ax)$. Let $Z(F_A)$ count distinct real zeros on $[0,2\pi)$, let $s(F_A)$ count actual sign changes on the same period, and define $Z(N)=\min_{|A|=N}Z(F_A)$. Thus $Z(F_A)\ge s(F_A)$; zeros are never counted with multiplicity.

## December 2026 manuscripts

[Logarithmic lower bound](lower-bound/logarithmic/README.md) · [PDF](lower-bound/logarithmic/main.pdf) · [XeLaTeX](lower-bound/logarithmic/main.tex)

The new candidate proof gives $s(F_A)\ge c\log N$ for all sufficiently large $N$ and all $N$-element subsets of the integers. The manuscript uses $d$ for the sign-change count. Internal AI review is complete. Independent expert review remains open.

## October 2026 manuscripts

Writing $L=\log\log(N+2)$, the manuscripts assert, with absolute constants,

$$c\left(\frac{L}{\log(2+L)}\right)^2\le Z(N)\le C N^{2/3}.$$

The lower bound holds for every $N\ge3$ and also bounds $s(F_A)$ uniformly over all such frequency sets. The upper construction applies to every integer $N\ge2^{42}$ and uses exactly $N$ distinct nonnegative integer frequencies. The lower expression grows faster than $\log\log N$, while a substantial gap between the two bounds remains.
(12.13 With the help of 6.3 Astra, we get $Z(N)\le C N^{2/3-1/25000}$ during one hour. Actually, it's mainly because I ran out of money, otherwise Astra could have achieved much better results. So I didn’t release the draft, after all, it should only take like $2 to get this result.)

| Package | Dated source | Documents |
|:--|:--|:--|
| [Upper bound](upper-bound/README.md) | September 30, 2026 | [PDF](upper-bound/littlewood22_N23.pdf) · [LaTeX](upper-bound/littlewood22_N23.tex), finite diagnostics |
| [Lower bound](lower-bound/README.md) | October 4, 2026 | [Main PDF](lower-bound/universal_superloglog_lower_bound.pdf) · [LaTeX](lower-bound/universal_superloglog_lower_bound.tex), extensions and certificates |

The upper manuscript retains its existing authorship and affiliation. The lower package preserves the finalized AI-assisted research sources. Internal mathematical review is evidence about the drafts, not external peer-review confirmation. Exact finite certificates and floating-point diagnostics have the limited scopes described in each package. A separate partial Lean development leaves the upper multiscale witness unproved and is not included here.

## Historical files

The root-level `littlewood22_manuscript.tex/.pdf`, `verify_textbook_proof.py`, and `littlewood22_lower_bound_roadmap_2026-08-27.md` remain as historical artifacts. The older upper manuscript has a logarithmic factor and is superseded by `upper-bound/`; the old lower roadmap is superseded by the proof drafts in `lower-bound/`. Consult the dated manuscripts and their references for the literature used in the arguments; this repository makes no independently established priority claim.

十月存档的上界稿给出 $O(N^{2/3})$；下界稿给出 $c[L/\log(2+L)]^2$，其中 $L=\log\log(N+2)$。这些结果已通过内部独立审查，外部核验、完整形式验证和优先权检索尚未完成，完整问题仍未解决。
