# Littlewood's Problem 22 · Zeros of cosine sums

For a finite set $A$ of distinct nonnegative integers, let $F_A(x)=\sum_{a\in A}\cos(ax)$. Write $Z(F_A)$ for its number of distinct zeros on $[0,2\pi)$, including tangencies, and $s(F_A)$ for its number of sign changes. Define $Z(N)$ as the minimum of $Z(F_A)$ over all such sets of size $N$.

## December 2026 manuscripts

The two candidate proofs propose the following bounds for every sufficiently large integer $N$, with absolute positive constants $c$ and $C$.

$$c\log N\le Z(N)\le C N^{2/3-1/25000}.$$

| Manuscript | Proposed result | Files |
| --- | --- | --- |
| [Upper bound](upper-bound/power-saving/README.md) · December 13 | A construction with exactly $N$ distinct nonnegative frequencies | [PDF · 11 pages](upper-bound/power-saving/main.pdf) · [XeLaTeX](upper-bound/power-saving/main.tex) |
| [Lower bound](lower-bound/logarithmic/README.md) · December 23 | At least $c\log N$ sign changes for every $N$-element set of integers | [PDF · 16 pages](lower-bound/logarithmic/main.pdf) · [XeLaTeX](lower-bound/logarithmic/main.tex) |

Both manuscripts are in Chinese and were prepared with AI assistance. The upper-bound argument was consolidated on December 23 and awaits independent review. The lower-bound draft underwent internal AI cross-checks and uses $d$ for the sign-change count. External expert review and formal verification remain open for both. The asymptotic order of $Z(N)$ remains undetermined.

两篇中文候选稿均提供 PDF 和 XeLaTeX 源码。上界稿的构造允许零频，计入所有相切零点。下界稿对任意整数频率集合给出变号点下界。上界新指数尚待独立审读，下界已做内部人工智能交叉审读。两篇均待外部专家核验。

## October 2026 manuscripts

Writing $L=\log\log(N+2)$, the manuscripts assert, with absolute constants,

$$c\left(\frac{L}{\log(2+L)}\right)^2\le Z(N)\le C N^{2/3}.$$

The lower bound holds for every $N\ge3$ and also bounds $s(F_A)$ uniformly over all such frequency sets. The upper construction applies to every integer $N\ge2^{42}$ and uses exactly $N$ distinct nonnegative integer frequencies. The lower expression grows faster than $\log\log N$, while a substantial gap between the two bounds remains.

| Package | Dated source | Documents |
|:--|:--|:--|
| [Upper bound](upper-bound/README.md) | September 30, 2026 | [PDF](upper-bound/littlewood22_N23.pdf) · [LaTeX](upper-bound/littlewood22_N23.tex), finite diagnostics |
| [Lower bound](lower-bound/README.md) | October 4, 2026 | [Main PDF](lower-bound/universal_superloglog_lower_bound.pdf) · [LaTeX](lower-bound/universal_superloglog_lower_bound.tex), extensions and certificates |

The upper manuscript retains its existing authorship and affiliation. The lower package preserves the finalized AI-assisted research sources. Internal mathematical review is evidence about the drafts, not external peer-review confirmation. Exact finite certificates and floating-point diagnostics have the limited scopes described in each package. A separate partial Lean development leaves the upper multiscale witness unproved and is not included here.

## Historical files

The root-level `littlewood22_manuscript.tex/.pdf`, `verify_textbook_proof.py`, and `littlewood22_lower_bound_roadmap_2026-08-27.md` remain as historical artifacts. The older upper manuscript has a logarithmic factor and is superseded by `upper-bound/`; the old lower roadmap is superseded by the proof drafts in `lower-bound/`. Consult the dated manuscripts and their references for the literature used in the arguments; this repository makes no independently established priority claim.

十月存档的上界稿给出 $O(N^{2/3})$；下界稿给出 $c[L/\log(2+L)]^2$，其中 $L=\log\log(N+2)$。这些结果已通过内部独立审查，外部核验、完整形式验证和优先权检索尚未完成，完整问题仍未解决。

## Historical note from December 13

The following note predates the release of the consolidated draft linked above.

> (12.13 With the help of 6.3 Astra, we get $Z(N)\le C N^{2/3-1/25000}$ during one hour. Actually, it's mainly because I ran out of money, otherwise Astra could have achieved much better results. So I didn’t release the draft, after all, it should only take like $2 to get this result.)
