# R15 · A twin-free 0/1 comparison set that saturates the one-sided parity gate

**What this tests.** The comparison below has actual binary support, individual logarithmic weights, no pairs at distance two, a long presieve and essentially full-level fixed-residue distribution at the indicated residue. It meets the indicated shifted-prime heavy-band tests. On the .265 rough shell its conditional parity average tends to **+1**, not the value \(\le .14\) sufficient in [R6](../../round06/sieve/r6-parity-axis.md). This is a limitation of these particular inputs together. It does **not** satisfy the hypothesis that the weighted variable consists of the genuine primes; it is not a counterexample to any theorem about them. In particular no simultaneous distribution at all residues, prime support, exact explicit formula or control of other shifts by the same model is asserted.

This builds on [the correlation seat's positive model](../../round14/correlation/top-saturation.md), not an independent proof of the zero-sum formula. We extend its presieve, give a variant at either chosen orientation, and implement a binary, internally twin-free set while retaining the tested averages. The sets may vary with X. All constants below have their usual asymptotic meaning.

## 1. Tests and parameters

Fix **one** \(\nu\in\{-2,2\}\), write \(m=n+\nu,\ L=\log X,\ U=\log L,\ Z=\sqrt L,\ z=e^Z\). Put
\[
 w=\exp(L^{4/5}),\qquad
 D_0=X\exp(-L^{4/5}U^3),\qquad
 M_0(n)=\prod_{p\le w}(1-1/p)^{-1}\cdot 1_{P^-(n)>w}.
\]
Products in the first factor are over primes. For each sufficiently large X there is a set \(\mathcal I_X\subset[1,3X]\cap\mathbb Z\), and \(W(n)=(\log n)1_{n\in\mathcal I_X}\), with the following properties.

* Every member has \(P^-(n)>w\). No two members differ by 2. For every member, \(n+\nu\) is a positive **composite**.
* For all fixed \(A,D>0\), \(X/L^D\le x\le3X\), and all odd \(d\le D_0\),
\[
 \sum_{\substack{n\le x\\n\equiv-\nu\bmod d}}W(n)
 =x/\varphi(d)+O_{A,D}\big(x/(d L^A)\big).                        \tag{P}
\]
The absolute errors summed over d are \(O_{A,D}(X L^{-A})\) on increasing A. In particular this is not just a dyadic mean-value test.
* For any **fixed** standard band parameters of [Hughes v1, §2 and Theorem 12](https://arxiv.org/html/2612.15815v1#S2), any nonempty fixed-size selection J of these bands at scale \(X/L^D\le x\le 3X/2\), and all \(|\xi(a)|\le1\), with \(A_J\) the products of one prime per selected band, we have
\[
 \sum_h\left|\sum_{\substack{a\in A_J\\x<ah-\nu\le2x}}
            \xi(a)\,[W(ah-\nu)-M_0(ah-\nu)]\right|
 \ll_{A,D} x(\log x)^{-A}.                                      \tag{B}
\]
This is at the one displayed model scale w in the allowed range: \(\kappa<\min(\vartheta,(1-2\vartheta)/3)\) implies \(\kappa<1/5\). Even arbitrary coefficients on the products work here. For multiplicative band coefficients and another admissible model scale, the two versions of the preprint's true-prime estimate, **if used**, transfer (B) by subtraction. No such input is needed at the displayed w.
* Let \(a=.265,\ \mathcal J=\{n:X<m\le2X,\ P^-(m)>X^a\}\),
\(T[W]=\sum_{\mathcal J}W(n)\), \(D[W]=\sum_{\mathcal J}W(n)\lambda(m)\), with \(\lambda=(-1)^\Omega\). Then
\[
 D[W]=T[W]+o(X/L),\qquad
 T[W]=(2\log((1-a)/a)+o(1))\,\mathfrak S X/L.                    \tag{S}
\]
Here \(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\). On the unweighted binary set divide the main scale by L. The same argument for (S) holds for any one fixed \(1/4<a<1/3\).

## 2. Base weights and the longer presieve

For \(m>0\) put
\[
 \Theta(m)=2-\sum_{\substack{p\mid m\\z<p\le z^2}}(2-\log p/Z),
\quad
 M(n)=M_0(n)[1+1_{P^-(m)>z}\mu(m)\operatorname{sgn}\Theta(m)],
\]
and set \(M=0\) for \(m\le0\). The values lie in \([0,2M_0(n)]\). For prime \(m>z^2\), M vanishes. The sign convention at 0 is immaterial; in fact any bounded real function of the complete \(z^2\)-smooth part, with value 1 at the empty part, works in the proof below if it lies in \([-1,1]\). On every term of (B) m has a band prime below z, so \(M=M_0\) there exactly.

We show (P) for M. Write \(T=x/d\), so \(\log T\ge L^{4/5}U^3-DU\). For the \(M_0\) term use the adjacent Bonferroni truncations after \(k=\lceil U^2\rceil\) and \(k+1\) factors at most w. For prime factors of d the forbidden class is automatically avoided, since d is odd and the residue is \(\pm2\). Each retained modulus \(e\) is squarefree, \((d,e)=1,\ e\le w^{k+1}\); summing the rounding errors therefore costs \(O(w^{k+1})\) before normalization. The factorial tail of the harmonic mass is at most \((O(U))^{k+1}/(k+1)!\), negligible to arbitrary log powers even after the \(O(L^{4/5})\) normalization. The resulting main term is
\[
 T\prod_{p\mid d,\ p\le w}(1-1/p)^{-1}
    =x/\varphi(d)+O_{A,D}(T L^{-A})
\]
since the ignored prime reciprocals total \(O(L/w)\). These estimates also handle d=1.

The perturbation is zero unless d is squarefree and \(P^-(d)>z\). In that case \(m=dq,\ n=dq-\nu\); apart from \(\mu(d)\) the signed coefficient is
\[
 h_d(q)=\mu(q)1_{(q,d)=1}1_{P^-(q)>z}\operatorname{sgn}\Theta(dq).
\]
Write \(u_d=1*h_d,\ h_d=\mu*u_d\) by exact Dirichlet convolution. Then \(|u_d(r)|\le2^{\omega(r)}\), and if \(p\mid r,\ p>z^2,\ p\nmid d\), the terms in \(u_d(r)\) pair by adjoining p to the squarefree divisors not divisible by p and cancel. Thus
\[
 \sum_r |u_d(r)|r^{-1+1/(2Z)}\ll L^{O(1)}
\]
by the Euler majorant, since \(p^{1/(2Z)}\le e\) through \(z^2\), and the larger factors of d contribute \(O(L e^{-2Z+1})\) to the prime sum. **Before opening the w-sieve**, the cost of \(r>T^{1/4}\) in \(q=rv\) is
\[
 \ll L^{4/5}\, T\sum_{r>T^{1/4}}\frac{|u_d(r)|}r
 \ll T L^{O(1)}\exp(-\log T/(8Z)).
\]
This is \(O_{A,D}(T L^{-A})\); the original proof with a factor \(w^{k+1}\) charged to this tail would not work here.

For the remaining r, the Möbius factor is \(\mu(v)\) and the upper endpoint is \((x+\nu)/(dr)\asymp T/r\). The lower restriction \(dr v-\nu>0\) affects at most two initial values altogether in q; it may be kept throughout. Expand \(1_{P^-(dr v-\nu)>w}\) by Bonferroni at depth k. The retained e must be coprime to dr except possibly at 2. In detail, if \(r\) is even then \(q\) is even and the prime 2 already kills the term, so restrict to odd r and odd v. For odd e we require \((e,dr)=1\), and the congruence \(dr v\equiv\nu\bmod e\) then gives a single reduced residue modulo \(2e\) after imposing odd v. Unlike the shorter presieve, one cannot assume \(w< P^-(d)\). The absolute error from the next level for each r, before normalization and its convolution weight, is
\[
 \ll (T/r)\,(O(U))^{k+1}/(k+1)!+w^{k+1}.
\]
Summing this over \(r\le T^{1/4}\) with \(|u_d(r)|\), the first cost still wins since \(\sum|u_d(r)|/r\ll L^{O(1)}\), and the second is \(T^{1/4+o(1)}\), using \(\sum_{r\le y}2^{\omega(r)}\ll y\log(2y)\). The retained Möbius sums with common upper endpoint are covered by [classical Möbius BV as in R11 §4](../../round11/lead/paper-only-hughes-strips.md): \(2w^k=(T/r)^{o(1)}\) and \(\log(T/r)\gg L^{4/5}\), so any requested power of L can be saved after summing absolute values over e. Choosing the exponent sufficiently large absorbs the r harmonic cost and the normalization. This proves (P) for M.

## 3. Simultaneous random rounding and exclusion of internal twins

Discard \(n<n_0=\lceil\exp(L^{4/5}U)\rceil\) in M; its entire mass is negligible compared with \(T L^{-A}\) in (P). This implies \(m>z^2\) on retained indices and \(3M(n)/\log n\le1\) for large X by Mertens. Assign independent uniform \([0,1]\) variables \(a_j,b_j\) to the integers, including the two outside neighbors near either endpoint. Select n if and only if
\[
 n\in[n_0,3X],\quad a_n<\min(a_{n-2},a_{n+2}),
 \qquad b_n<3M(n)/\log n .
\]
The two local minima at distance 2 cannot coexist. The probability of a local minimum is \(1/3\), so \(\mathbb EW(n)=M(n)\) on the retained range. In each class modulo 6 all tested triples of a variables are disjoint and all b variables independent. Consequently for real deterministic coefficients \(c_n\) and \(\Delta_n=W(n)-\mathbb EW(n)\), Hoeffding's inequality on each class and a union bound give
\[
 \Pr\left(\left|\sum_n c_n\Delta_n\right|>t\right)
 \le12\exp\!\left(-\frac{c\,t^2}{L^2\sum c_n^2}\right)              \tag{4}
\]
for an absolute \(c>0\), omitting the trivial zero vector. Independence between the six classes is not needed.

For (P) take \(c_n\) to be the progression indicator up to each integer x and \(t=(x/d)\exp(-U^2/10)\). The probability of **any** failure for \(X\exp(-U^2)\le x\le3X,\ d\le D_0\) tends to zero, since \(\sum c_n^2\le 1+x/d\) and \(x/d\ge\exp(L^{4/5}U^3-U^2)\). Rounding a real x to an integer does not change the conclusion. For (S) include the indicator of \(\mathcal J\) and its product with \(\lambda(m)\), with \(t=X\exp(-U^2/10)\).

For (B), eventually \(a\le X^{.1}\) and \(1\le h\le 4X\exp(-U^2)\) on every fixed admissible selection: at least one prime of a is \(>\exp((\log x)^\kappa)\). This observation allows a single rounding for all these eventual tests, without uncountably many parameter choices. Take **all** real signs indexed by these two full intervals, and every integer interval \(I\subset[1,3X]\). In
\[
  \sum_{n\in I}\Delta_n
          \sum_{\substack{ah=n+\nu\\ a\le X^{.1},\ h\le4X e^{-U^2}}}
                  \epsilon_a\epsilon'_h
\]
the coefficient squares sum to \(O(XL^3)\) by the divisor second moment. The log of the number of choices is \(O(L+X^{.1}+X e^{-U^2})\). Use (4) at \(t=X\exp(-U^2/10)\); the negative exponent has magnitude \(\gg X\exp(-U^2/5)L^{-5}\), dominating this log. Thus with probability tending to one **all** tests hold. By convexity this also controls all real coefficients in \([-1,1]\), in particular allowing zero outside \(A_J\); splitting into real and imaginary parts costs at most 4 for complex weights on both factors. Duality on h gives the sum of absolute values. Finally \(M=M_0\) on the required terms and \(x\ge X/L^D\), so the total cost is smaller than \(x(\log x)^{-A}\). This proves (B) and the joint existence at every large X.

## 4. Rough parity

On \(\mathcal J\), for large X, \(\Theta(m)=2\). Non-squarefree m have total count \(\ll X\sum_{k>X^a}k^{-2}\ll X^{1-a}\), hence negligible even with logarithmic weights. Because \(a>1/4\), the only surviving squarefree composites have \(\Omega(m)=2,3\). The factor \(1+\mu(m)\) leaves only the two-prime layer with multiplier 2; by construction exactly the same support restriction holds after rounding. Thus \(D[W]=T[W]+o(X/L)\).

To compute \(T[W]\), by the concentration above it suffices to evaluate
\(2\sum_{X<qr\le2X,\ X^a<q<r} M_0(qr-\nu)\)
over primes q,r. Fix q and expand the w-sieve, restricting to odd factors e since n is odd and keeping the full normalization. No such e has a common factor with q. For \(r\) use ordinary prime BV at the endpoints \(X/q,\ 2X/q\) (and q where q is the lower bound); equivalently use its usual maximal-prefix form. All endpoints when needed are \(\gg\sqrt X\) except the lower q in a clipped range, which is itself \(\ge\sqrt X\) there. The moduli \(e\le w^{k+1}=X^{o(1)}\) have reduced class \(r\equiv\nu\bar q\bmod e\). Both adjacent Bonferroni sums, aggregated over q, have total BV error \(O_A(X L^{-A})\), since \(\sum_{X^a<q\le\sqrt{2X}}1/q=O_a(1)\) over primes and the normalization is logarithmic. The factorial main-term gap with \(\sum_{2<p\le w}1/(p-1)=O(U)\) is negligible. The local multiplier including the 2 factor of the w-sieve is
\[
 \prod_{p\le w}(1-1/p)^{-1}\prod_{2<p\le w}(1-1/(p-1))
    =\mathfrak S+o(1).
\]
The prime pair products themselves have count
\[
 (1+o(1))\,\frac X L\int_a^{1/2}\frac{dt}{t(1-t)}
 =(\log((1-a)/a)+o(1))X/L .
\]
Indeed the clipped range \(q\in[\sqrt X,\sqrt{2X}]\) costs \(O(X/L^2)\); elsewhere apply the PNT first to r then Mertens to q. This proves (S). For any prescribed finite list of comparable rough cells use the same extra concentration tests; no appeal to a law of independence of arbitrary prime patterns is made.

**Interpretation.** This strengthens the comparator as a stress test. Merely adding nonnegative 0/1 support, the roughness here, the displayed weighted distribution, or the stated band rows does not guarantee the needed sign. The true primes obey further restrictions absent here, including the absence of **all** proper factors, not only the subpower ones. The comparator cannot be used in their place in a genuine two-sided identity or an Euler product argument.
