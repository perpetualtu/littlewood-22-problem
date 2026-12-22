# A logarithmic lower bound for sign changes of cosine sums

**Candidate proof · 23 December 2026 · Chinese · 16 pages**

[Read the PDF](main.pdf) · [Download the XeLaTeX source](main.tex) · [Checksums](SHA256SUMS)

For any sufficiently large integer $N$ and any set $A$ of $N$ distinct integers, put $f_A(x)=\sum_{a\in A}\cos(ax)$. Write $d(f_A)$ for the number of distinct sign changes and $Z(f_A)$ for the number of distinct zeros in $[0,2\pi)$. The proposed bound is

$$Z(f_A)\ge d(f_A)\ge c\log N$$

with an absolute constant $c>0$. The statement allows zero, pairs of opposite frequencies and arbitrarily large maximum frequencies. Tangencies count toward $Z$.

The proof uses a family of short integer multipliers, local ranks of coefficient windows, a bound on additive relations across scales and a product of Fejér kernels. Section 4 treats the exceptional frequencies. Sections 6 and 7 control the distribution of occupied frequency intervals. Sections 8–12 estimate changes in the smoothed coefficients and sum the resulting inequalities.

This AI-assisted research draft has undergone internal AI cross-checks. External expert review and formal verification remain open. The comparison with [Korsky, Theorem 1.1](https://hexagonmath.org/2612.00923v1) refers to that version only. The tensor operations in the proof are elementary. The arithmetic tensor geometry comparison theorems are not used.

To build locally, run the following twice in this directory with a TeX distribution that includes ctex and Fandol fonts.

~~~sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
~~~

中文稿给出普适对数下界候选证明。第 4 节和第 6–12 节是建议优先复核的部分。现有意见来自内部人工智能交叉审读，尚待独立人工审查。
