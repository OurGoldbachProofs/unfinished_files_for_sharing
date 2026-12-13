# A fixed-scale obstruction to Lai's LPCD and its distinction from Liu's form factor

12 December 2026. Static preprint check. This note concerns a specific normalization in Lai's Hypothesis 3.1. It leaves Liu's form-factor conjecture open.

## 1. Pinned evidence

The files below are private working copies of public sources. I fetched each PDF twice, matched the two SHA-256 digests and checked the text extraction after normalizing line endings. I also read the images of the formulas identified in §2, the principal pair formula in §3 and the argument bound used below. No formalization is asserted.

| authors and source | local files | PDF SHA-256 |
|---|---|---|
| Chun Wing Lai, [*A Conditional Goldbach Theorem via Local Pair Correlation Decay and the Li–Liu Framework*, Zenodo 24982641 v1, pp. 3–5](https://zenodo.org/records/24982641/files/Goldbach_LPCD.pdf#page=3) | PDF, text lines 101–127, 187–235 | 329b0d277c5e22e491cf057743592a20e9d19d7238e7eb501ae4ffb4f800c01b |
| Travor Zihao Liu, [*The Goldbach problem and random matrix theory*, Hexagon 2612.01049v1, 10 December 2026](https://hexagonmath.org/2612.01049v1) | PDF, text lines 297–306, 425–445, 454–541, 599–613 | e12a90fc0da101115ec1ad64658095afad09bf94d4e69de2bddfbf6d6813200d |
| E. Carneiro, V. Chandee and M. B. Milinovich, [*A note on the zeros of zeta and L-functions*, arXiv 1503.00955v1](https://arxiv.org/pdf/1503.00955v1#page=14) | PDF, text lines 538–556, 1518–1538 | b316920ab53f321940cd84deded1a5efcf2496dd9b9b5cfab64a5fe557a4b015 |

The text-file SHA-256 digests in table order are 9b10a9ced4ad39804eef2801fe25207ffa4ae6abcad7f2993aeba28c3ee264d1, 2a0be0ed553fb1af2895c7d3f7995745d3dc0a5e93669fa042ccf590b7ec68f0 and 81614f9c749dd55d2839e0d5db44ca532bed6ec34d81d130cf1561a74caae990.

## 2. Why the printed LPCD cannot be used under GRH

Lai's [Hypothesis 3.1, pp. 3–4](https://zenodo.org/records/24982641/files/Goldbach_LPCD.pdf#page=4) orders the imaginary parts $\gamma$ of the nontrivial zeros written as $1/2+i\gamma$. For a height cutoff $T$ it uses the list $\Gamma_T$ of zeros with $|\gamma|\le T$. With $\ell=1$ its assertion entails, for each fixed smooth test $w$ supported on an interval of length 1,
\[
    \frac1{|\Gamma_T|}\sum_{\substack{\gamma,\gamma'\in\Gamma_T\\\gamma\ne\gamma'}}
                  w(\gamma-\gamma')=O_w(1)                              \tag{1}
\]
uniformly in $T$. Indeed the stated model integral is finite and the error $O(\ell^{1+\alpha})$ is bounded at $\ell=1$. There is no conductor or height scaling of the ordinates in that formula. Only the consequence (1) is needed, so replacing the printed squared sinc kernel by another bounded kernel would leave the obstruction in place.

**Countercheck under exactly the assumed GRH.** Take modulus 4. Its sole odd character $\chi$ is primitive and real. Choose $0\le w\in C_c^\infty((-1/2,1/2))$ with $w\ge1$ on $[-1/4,1/4]$. Let $M$ count the zeros with multiplicity up to absolute height $T$, with $T$ avoiding zero ordinates, and let $m$ be their maximal multiplicity. The zero count [Carneiro–Chandee–Milinovich (4.1), p. 6](https://arxiv.org/pdf/1503.00955v1#page=6), Stirling's formula and [Example 8, p. 14](https://arxiv.org/pdf/1503.00955v1#page=14) give, under GRH,
\[
 M\asymp T\log T,\qquad m\ll \log T/\log\log T .                         \tag{2}
\]
For the second bound take the jump at a positive ordinate of the zero-count formula. The gamma-factor integral is continuous and the two argument terms on either side have size $O(\log(2+t)/\log\log(3+t))$ for large $t$. The remaining bounded term costs $O(1)$, and bounded heights have finitely many zeros. Negative ordinates follow by conjugation. This uses the bound on the argument at general height in Example 8, separate from its central-order bound.

Split $[-T,T]$ into $J\le8T+2$ subintervals of length at most $1/4$, and denote their counts by $M_j$. With multiplicities retained and even after deleting all pairs of equal ordinates, the left side of (1) is at least
\[
     \frac{\sum M_j^2-\sum_\gamma m_\gamma^2}{M}
        \ \ge\ M/J-m\ \longrightarrow\ \infty ,
\]
where $m_\gamma$ is the multiplicity at a distinct ordinate. In the convention that $\Gamma_T$ is a set of distinct ordinates, its cardinal $D$ satisfies $D\ge M/m$, and the corresponding lower bound is $D/J-1\gg\log\log T$. Both contradict (1). The same reasoning works if one starts at an arbitrarily large fixed even modulus and uses the nontrivial zeros for its odd characters. For a fixed finite family the total counting asymptotic and maximal-multiplicity bound change at most by fixed modulus-dependent factors. The contradiction needs no assumption about constants as the modulus varies.

Hence the conjunction of GRH and the printed LPCD is inconsistent, irrespective of the later passage to the off-diagonal quadratic form. This gives no conclusion on Goldbach or on the truth of other zero-statistic conjectures.

## 3. The separately requested Hexagon paper

[Liu §1.2, p. 4](https://hexagonmath.org/pdf/2612.01049v1#page=4) states the Dirichlet GRH convention throughout and takes zeros of primitive inducing characters, counted with multiplicity. [Corollary 1.1 (1.10), p. 6](https://hexagonmath.org/pdf/2612.01049v1#page=6) has all of the following features.

- The difference variable is $(\gamma-\gamma')\log N/(2\pi)$, with a smooth height weight on each zero.
- There is an average over odd characters of one modulus, followed by a limit in $N$. The diagonal appears separately as $\varphi(0)$, and the continuous density is $1-(\sin\pi u/(\pi u))^2$.
- The stated test has Fourier support in $[-1,1]$. Theorem A gives the leading expansion in that frequency interval under the standing GRH assumption.

Liu's [Hypothesis (FF−) (1.11), p. 6](https://hexagonmath.org/pdf/2612.01049v1#page=6) adds a finer expansion on $1\le\alpha<2$. At $\alpha=1$ its error is $O(N^{-1/2+\varepsilon})$. The error printed in Theorem A at that endpoint includes $O((\log\log 3N)^3)$ and does not supply this finer precision. [Theorem B (1.13), p. 7](https://hexagonmath.org/pdf/2612.01049v1#page=7) identifies the precise endpoint expansion for every compactly supported smooth $W$ on $(0,1)$ with the smoothed (HL+) statement. Under (HL−), Theorem C identifies (HL+) and (FF−). These are relationships conditional on the corresponding assumptions. The fixed-$\ell$ obstruction above never arises in the same form here because the scale, averaging and tests differ.
