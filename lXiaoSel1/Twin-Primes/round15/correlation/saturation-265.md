# R15 | The saturation comparison passes the .265 one-endpoint rough tests

**Scope.** This is a check of [the R14 comparison](../../round14/correlation/top-saturation.md), not a bound on the true signed prime-side parity. It tests the **same one-sided** progression and band information and the scalar numerical gates indicated below. The comparison is not automatically compatible with switching the two ends, with every shifted-prime estimate, or with a model requiring the marked output to be a true prime.

## 1. One fixed orientation and the count

Use the dyad \(m\in(X,2X],\ n=m-\nu,\ \nu=2\) or \(-2\) fixed, \(L=\log X,\ S=2\prod_{p>2}(1-1/(p-1)^2),\ H=SX/L^2\). In this note M always means the nonnegative comparison weight from R14 with \(m=n+\nu\) and ambient parameter X. Either orientation works separately since the CRT class \(-\nu\) is reduced at every odd modulus. In particular \(\nu=-2\) agrees with [R6](../../round06/lead/rough-parity-gate.md). Take
\[
 M_0(n)=1_{P^-(n)>w}\prod_{p\le w}(1-1/p)^{-1},\quad
 w=\exp((\log L)^2),\quad z=e^{\sqrt L},
 \quad M(n)=M_0(n)\,[1+\mu(m)\operatorname{sgn}\Theta(m)1_{P^-(m)>z}],
\]
where \(\Theta\) is as in R14. The evaluation of the main term below also holds for \(\log w\le L^{.8}\) tending to infinity. Set \(a=53/200=.265\). Replace the prime count weight by \(M(n)/L\), and let \(T,D,C_j\) denote its total, Liouville-signed total and \(\Omega(m)=j\) total on \(P^-(m)>X^a\). Then
\[
 C_1=0,\quad C_3=o(H),\qquad
 \frac{T}{H},\ \frac{D}{H},\ \frac{C_2}{H}
        \ \longrightarrow\ 2\log(147/53)=2.04028134645\ldots .     \tag{1}
\]

Indeed \(X^a>z^2\), so \(\Theta(m)=2\) throughout. Also \(4a>1\). For squarefree m, M vanishes on the prime and three-prime shells, and is \(2M_0\) on the two-prime shell. For nonsquarefree rough m with a prime factor repeated, the count is \(O(X^{1-a})\) by summing \(2X/p^2\); multiplying by any fixed log powers is harmless. For a squarefree-only count, the three-prime shell is exactly zero.

For the remaining shell write \(m=pq\) with \(X^a<p\le\sqrt{2X},\ p<q\), and \(X<pq\le2X\). Fix p and expand the small-prime exclusion in \(M_0(pq-\nu)\) for odd primes \(\ell\le w\) by the two adjacent Bonferroni cuts of orders \(\lceil100\log L\rceil\) and one more. At 2 the survivor is automatic, and the factor 2 in the normalization remains. All moduli e have \(e\le w^{100\log L+2}=X^{o(1)}\) and prescribe one reduced class \(q\equiv\nu p^{-1}\bmod e\). The endpoints \(\max(p,X/p),2X/p\) are both comparable to \(X/p\), and the [classical BV bound](../../round01/repository/two-shell.md) at both endpoints costs \(O_A((X/p)L^{-A})\) for every fixed A, absorbing the normalizer. The two main terms differ by at most an arbitrary log saving by the elementary symmetric bound with \(\sum_{\ell\le w}1/(\ell-1)=O(\log L)\); changing 100 to a larger fixed constant as needed is allowed. The resulting common multiplier relative to prime q is
\[
       2\prod_{2<\ell\le w}
       (1-1/\ell)^{-1}(1-1/(\ell-1))=S+o(1).
\]
The errors sum over p by \(\sum 1/p=O(1)\) on this range. The usual PNT gives \((X/L)\int_a^{1/2}dt/[t(1-t)]\) to leading order for the underlying semiprimes: the thin range \(\sqrt X<p\le\sqrt{2X}\) costs \(O(X/L^2)\). Multiplying by \(2S/L\) proves (1). The same argument on any fixed sub-band of p gives the relative multiplier 2 there. It does not give a pointwise statement on every individual p.

## 2. Compatibility even at the limiting ordinary linear-sieve level

The model fixed-residue estimate [R14 (2)](../../round14/correlation/top-saturation.md) works on this dyad by subtracting two common endpoints (the proof is unchanged for \(x\le 2X+2\)). For our original w it supplies arbitrary log savings in sum over \(d\le X^\sigma\), for **each fixed** \(\sigma<1\). Positivity and the one-dimensional [Rosser–Iwaniec upper and lower bounds used in R9](../../round09/red/true-signed-strip.md) therefore apply with local probabilities \(1/(p-1)\) at odd p. Let \(\sigma\uparrow1\) **after** taking the large-X limit. Then \(s=\sigma/a\to200/53\in(3,4)\), and the ordinary lower and upper coefficients in H units become respectively
\[
 \begin{aligned}
 e^{-\gamma_{\rm E}} f(1/a)/a&=2\log(1/a-1)=2\log(147/53),\\
 e^{-\gamma_{\rm E}} F(1/a)/a&=2\left(1+\int_1^{1/a-2}\frac{\log t}{1+t}\,dt\right)
          =2(1+c_3(.265)).
 \end{aligned}
\]
The second identity follows from \((sF(s))'=f(s-1)\) on \(3<s<4\), and the [R6 triple mass formula](../../round06/sieve/r6-parity-axis.md). Thus the model realizes the **lower endpoint**, not just an interior point, even with the distribution level tending to one. The upper endpoint is approximately \(2.195019\). This does not give either coefficient for the true primes at level one.

In particular the model passes a true-prime lower coefficient near .804, the ordinary \(4/7\) upper coefficient \(7/2\), an upper coefficient \(10/3\) at level .60, and the [R6 triple upper bound](../../round06/sieve/r6-parity-axis.md) of .320021, taken just as scalar tests. The arithmetic and the full-model AP test give stronger checks than comparing those numbers alone. On the other hand \(D/T\to1\): the model fails every proposed gate \(D/T\le c\) with fixed \(c<1\). This ratio is not the same as the raw signed double-rough sum with the second endpoint rough up to a **fixed positive power**, to which the comparison does not transfer.
