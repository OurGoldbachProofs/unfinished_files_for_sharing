# R44b · Larger micro pools; simultaneous progressions sharing their step

**Inputs.** Apply [R44a](extra-prime.md) with the changes below. The progression argument is conditional only on obtaining a successful vertex via the separate rectangle assembly; we do not assume success for a prescribed multiplier. The three-term version uses [Kelley–Meka, *Strong Bounds for 3-Progressions*, v6, Theorem 1.1, p. 1](https://arxiv.org/pdf/2302.05537v6#page=1). A stronger variant for every fixed length uses the stated theorem of [OpenAI, *Quasipolynomial Bounds for Arithmetic Progressions*, pinned 0a7d702, introduction, lines 7–25](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/00-introduction.tex#L7-L25), label `ap:main`. This is an external preprint input for that variant, not an independent validation or a Lean replay. The pinned [Lean catalogue](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/formalization.yaml) has no entry by this title. The three-term claim does not need the latter paper.

## 1. Replacing the pools

Keep n fixed and sufficiently large, \(L=\log X\), \(.001\le\delta\le.006\), and put
\[
   \alpha=1/(100n),\qquad Y_i=\exp\big(L^\alpha16^{i-1}\big).
\]
The width \(1+.01/n\) and residue cells are unchanged. In [R44a](extra-prime.md):

* The product of all micro primes has log \(O_n(L^\alpha)=o(L)\), and each micro prime exceeds every fixed power of L eventually. Their intervals remain disjoint from one another and from r and the macro pools. In particular \(e=r e_0\le X^{.02}\) and \(\sum_{\ell\mid e}1/(\ell-2)=o(1)\). The earlier half-level proof uses only this small divisor sum and the lower bound on the axis lengths; its centered low conductor calculation and large sieve are unchanged. This argument by itself does not grant a boosted price for the power axes.
* In Hughes the start \(L^\alpha\) exceeds \(C_\flat\log\log x\) and is below \((\log x)^{1/20}\) at each required scale. The n fixed bands and their widths are admissible. The counts in §§2–3 become respectively \(\gg_n x/L^{2+n\alpha}\) and \(\gg_n x/L^{3+(n-1)\alpha}\), since a prime axis of length \(\asymp_n Y_i\) has density \(\asymp_n L^{-\alpha}\) even in its prescribed fixed class. This leaves ample room for exponent 50. In the model all micro factors exceed the polylogarithmic cutoff. The output logarithms have errors \(O_n(L^\alpha)\) in place of \(O_n(\log L)\); after normalization these are still \(o(1)\). The comparison of \(\log(Y_i X^z)\) and \(zL\) likewise has relative error \(o(1)\). The BV estimate on q remains uniform in the resulting residue class and does not require prime divisors of the multiplier to be bounded by log powers.
* The vertex-score second moments in §3 still hold. In particular the diagonal \(O(L^2\log Y_i/Y_i)\) tends to zero, and the progression average over a second micro prime only requires ordinary BV in its own range \(Y_i\). The exceptional factors of the other fixed primes remain bounded.

The same replacements also work in R43 **for the half level, moments and means only**, without the extra r, by deleting the terms involving r. R43's original arbitrary-subset stronger price for a polylogarithmic multiplier must not simply be applied to the enlarged micro pools.

## 2. Simultaneous common differences

Suppose a successful vertex furnishes a common multiplier a and two sets \(A_+,A_-\) of prime partners, at possibly different scales \(V_+,V_-\) among the micro and power pools, with \(ap\pm2\) prime on the corresponding set. A fixed positive score as in R43 (2) implies
\[
             |A_\pm|\gg_n\frac{V_\pm}{L\log V_\pm}
                    \gg_n \frac{V_\pm}{L^2},
             \qquad \min V_\pm\ge\exp(L^\alpha).
\]
Indeed each full prime cell has \(\gg_n V/\log V\) members and the score normalization is \(O_n(L)\). In particular each count exceeds \(\exp(L^\alpha/2)\) eventually. Both sets may depend on a and X.

Put \(M=\lceil 2\min(V_+,V_-)\rceil\). Averaging differences between members of the two sets yields an integer shift b for which the smaller-scale set intersected with a translate of the other contains a set \(A\subseteq[1,M]\) of size \(\gg_n M/L^4\): the total number of pairs is \(|A_+||A_-|\) and there are only \(O(\max V_\pm)\) possible shifts. Thus for suitable integers \(b_+,b_-\) (one zero) we have \(A+b_\pm\subseteq A_\pm\). In particular this uses **one fixed translation**, not two unrelated progression theorems.

For \(k=3\), or any fixed \(k\ge3\) using the additional preprint, the cited result gives the following: the greatest size of a subset of \([N]\) free of positive-step k-progressions is at most \(C_k N\exp(-c_k(\log N)^{\epsilon_k})\) with positive constants. This is \(o(N/L^4)\) uniformly for \(N\ge \exp(L^{\alpha/2})\). Hence there are \(x\in A\) and an integer \(D>0\) such that simultaneously, for \(0\le j<k\),
\[
        p_{\pm,j}=x+b_\pm+jD,\qquad a p_{\pm,j}\pm2
                   \quad\hbox{are prime}.
\]
The two partner progressions have the **same** step D and the two output progressions have the same step aD. All factors remain in the originally selected cells and are prime to a. There is no requirement of equality, proximity, or prescribed difference between the two initial partners. In fact their residue requirements modulo 3 are different.

More quantitatively there are \(M^{1-o(1)}\) distinct choices of D with this same pair of translations. For each \(1\le t\le M/(2\exp(L^{\alpha/2}))\), partition \([1,M]\) into residue classes modulo t. At least one class has relative A-density \(\gg_n L^{-4}\), and every class has length at least \(\exp(L^{\alpha/2})\) in its compressed interval. Applying the bound there gives a step \(D\le M\) divisible by t. Each such D accounts for at most \(\tau(D)=M^{o(1)}\) values of t by the elementary divisor bound. This proves the quantitative assertion. The argument neither selects \(a=1\) nor produces a twin pair.

## 3. After freezing the multiplier grid: sparse sets and many possible simultaneous steps

Here is the version that applies **after** the base axes of [power-grid §4](../lead/power-grid.md) have all been frozen. Let \(\ell=\log L,\ D=\exp(L^\alpha)\). Assume the two partner sets are in intervals of lengths \(N_\pm>D^{.99}\), with respective densities at least \(\theta=\exp(-\ell^A)\), A fixed. They work for every product a in the grid. Write \(M=\min N_\pm\) (integer lengths).

Averaging signed differences between members gives one pair of translations as in §2, with intersection of size at least \(\theta^2 M/2\), since there are at most \(N_++N_-\) differences. Translate the shorter interval to \([1,M]\). For any
\[
           1\le t\le M/(2\exp(L^{\alpha/2}))
\]
one residue class modulo t in that interval has at least the same relative density. Its length N after compression is \(\ge\exp(L^{\alpha/2})\). The bound of §2 is \(o(N\theta^2)\) there, since \(L^{\alpha\epsilon_k/2}\) dominates any fixed power of \(\ell\). Hence with the same translations there are at least \(M^{1-o(1)}\) *distinct* simultaneous positive differences \(D'\) by the divisor argument. Every such choice works for every base product, giving output step \(aD'\) for each a. No prime-factor coordinate of the base grid is required to have step \(D'\).

In fact the progression count in power-grid §4 applied directly to this intersection gives at least \(M^2\exp(-\ell^B)\) common-step progressions for some fixed B (powers may depend on n,k,A). Each gap has at most M starts. Thus one can keep at least \(M\exp(-\ell^{B'})\) different gaps each supporting at least \(M\exp(-\ell^{B'})\) starts with the same translations: remove all gaps with fewer than half the average certified count per possible gap, and use the bound M on each remaining gap. This last strengthening uses only the stated one-dimensional progression result and the counting argument in that note.
