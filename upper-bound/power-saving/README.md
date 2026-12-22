# A candidate power saving for Littlewood's cosine zero problem

**Research notes dated 13 December 2026 · Consolidated on 23 December 2026 · Chinese · 11 pages**

[Read the PDF](main.pdf) · [Download the XeLaTeX source](main.tex) · [Checksums](SHA256SUMS)

For every sufficiently large integer $N$, the manuscript proposes a set $A$ of exactly $N$ distinct nonnegative integers such that the number of distinct zeros of $\sum_{a\in A}\cos(ax)$ on $[0,2\pi)$ satisfies

$$Z(F_A)\le C N^{2/3-1/25000}.$$

The count includes tangencies. The construction allows the zero frequency.

## Proof outline

- Sections 1–3 select harmonics and construct real coefficients by a quadratic phase sum.
- Sections 4–5 estimate Fourier error under mixed-radix rounding. Each active frequency belongs to a single harmonic band.
- Section 6 adds two independent families of low-frequency blocks to estimate the measure of the small-value set.
- Section 7 controls the number of distinct zeros and chooses the parameters for each sufficiently large $N$.

The consolidated version keeps the original equation labels (W1)–(W14) and incorporates the supporting arguments from the earlier working notes. The [September upper-bound manuscript](../littlewood22_N23.pdf) explains the preceding multiscale approach.

**Review status.** This AI-assisted candidate proof awaits independent mathematical review. The checks on the earlier upper bound do not certify this exponent. No claim of priority, optimality or formal verification is made.

To build locally, run the following twice in this directory with a TeX distribution that includes ctex and Fandol fonts.

~~~sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
~~~

本稿将 12 月 13 日的单谐波频段、旋转量化与加权误差笔记及所需引理合并为一篇。保留原候选指数，尚待独立审读。较早版本的审读意见不能直接用于本稿。
