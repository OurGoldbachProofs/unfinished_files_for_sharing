# R4 / two parity models localized beyond all the marked bands

**Paper statement for independent review.** This is an information-separation argument, not a conjecture about primes. The unrestricted \(1+\lambda(m)\) label of [R3](../../round03/literature/liouville-short-divisor-barrier.md) is visibly wrong against a global test with \(f(m)=\lambda(m)\); one cannot claim that it matches recent shifted-prime results. Localizing the switch repairs that defect. The two tables below have different guarantees and neither is a genuine prime predicate.

## 1. Parameters and two outputs

On \(I=(X,2X]\), let \(n=m+2\), \(L=\log X,\ \ell=\log L\), and set
\[
 w=e^{L^{1/3}},\qquad Z=\exp(L/\ell^3),\qquad
 R(m)=1_{P^-(m)>Z},\qquad
 W(n)=\prod_{p\le w}\frac{p}{p-1}1_{p\nmid n},\qquad
 \theta(n)=(\log n)1_{\mathbb P}(n).
\]
Here \(p\) is prime and \(\lambda(m)=(-1)^{\Omega(m)}\). The symbol \(Z\) in this note is a new cutoff, **not** the \(Z\) of any cited preprint. For each sufficiently large \(X\), independently mark the integers \(m\in I\) with probability \(U(m)/\log n\), where
\[
 U(m)=W(m+2)(1+\lambda(m)R(m)).
\]
The probabilities lie in \([0,1]\) since \(2W\ll L^{1/3}\). Write \(V(n)=(\log n)1_{\rm marked}(m)\). Define a hybrid on the same realization by
\[
 V_{\rm edit}(m+2)=R(m)V(m+2)+(1-R(m))\theta(m+2).
\]
Thus **V** is a full model; **the edit** uses true prime labels everywhere except on \(R\). For both, prime \(m\) always have label zero; nonzero outputs survive the \(w\) presieve. For every fixed \(a>0\), eventually \(Z<X^a\). On all fixed-power rough inputs both tables use the R3 probabilities. They admit simultaneous realizations with the R3 shell counts at \(a=.175\): in units \(H=S X/L^2\), \(S=2\prod_{p>2}(1-(p-1)^{-2})\), the prime shell has zero hits; \(E_2\cup E_3\) has \(3.1011948\ldots+o(1)\), \(E_4\cup E_5\) has \(.1063726\ldots+o(1)\), and the whole rough set has \(3.2075675\ldots+o(1)\). The true-row off-diagonal test fails with its left side \(>4.463 S^2 X/L\), against \(3.25 S^2 X/L\), by the same Cauchy argument. The realizations are dyadic, not a global arithmetic function.

## 2. Size of the switched part, including all adaptive divisor-bounded weights

For a fixed integer \(C\ge1\), let \(d_C\) count ordered \(C\)-factorizations (ones allowed). Then
\[
 \sum_{m\in I}R(m)d_C(m)\big(W(n)+\theta(n)+V(n)\big)
 \ll_C \frac X L \ell^{3(C+1)}                                      \tag{1}
\]
with probability tending to one. In particular, even **after** the table is chosen,
\[
 \sup_{|f(m)|\le d_C(m)}
 \left|\sum_{m\in I}f(m)(V_{\rm edit}(n)-\theta(n))\right|
 \ll_C \frac X L\ell^{3(C+1)}.                                    \tag{2}
\]
There is no multiplicativity restriction in (2); arbitrary subsets and signs are allowed because the left side is bounded by the total weighted changed mass. This is **not** an \(o(X/L)\) bound.

**Proof.** In each ordered factorization of \(m\), choose one largest factor \(r\ge X^{1/C}\) and let \(v=m/r\). There are at most \(C\) choices for its position and at most \(d_{C-1}(v)\) ways to fill the remaining positions for a given \(v\); for \(C=1\) take \(v=1\) alone. We can overcount by allowing every \(r\) in \((X/v,2X/v]\), with \(Y=X/v\ge X^{1/C}/2\). We have \(P^-(v)>Z\). Sift \(r\) to \(Z\), and \(vr+2\) to \(z\) where \(z=w\) or \(Z\). For \(p\le z\) the two forbidden classes are 0 and \(-2v^{-1}\) modulo \(p\), distinct except at 2. For \(z<p\le Z\) only 0 is forbidden. The count is
\[
 \ll_C Y/(\log Z\log z).
\]
Indeed the product of local survivor fractions is of that order by Mertens. Bonferroni at consecutive orders \(2J,2J+1\), \(J=\lceil c_A\ell\rceil\), gives an elementary-symmetric gap \(\ll_A Y L^{-A}\) for large enough \(c_A\) since \(\sum_{p\le Z}2/p=O(\ell)\). The CRT rounding cost is at most \((2Z)^{2J+2}=X^{o(1)}\), negligible against any fixed negative log power times \(Y\). Choose \(A>4\). Consequently the \(W\) contribution for fixed \(v\) is \(\ll Y/\log Z\), and the \(\theta\) contribution is \(\ll LY/\log^2 Z\). The harmonic cost for \(v\) is at most \(\prod_{Z<p\le2X}(1-1/p)^{1-C}\ll_C \ell^{3(C-1)}\). This proves the deterministic bounds and the expectation bound for \(V\) since \(U\le2W\).

For concentration, \(\sum_{m\le2X}d_C(m)^2\le\sum_{m\le2X}d_{C^2}(m)\ll_C X L^{C^2-1}\). The first inequality holds prime-power by prime-power: a pair of ordered decompositions of an exponent gives row and column sums of at least one nonnegative integral \(C\times C\) matrix, and each matrix gives just one pair. The last bound follows by summing \(C^2-1\) factors harmonically. Hoeffding at \(X/L^2\) therefore has failure probability at most \(2\exp(-c_C X/L^{C^2+5})\) for the \(V\) term. This proves (1). All stated high-probability events can be intersected for any fixed finite list of constants and accuracies.

## 3. Full model V: all short-divisor observations, adaptive multiplicative tests, marked bilinear tests

**Short-divisor observations.** For fixed \(\eta>0\), each \(d\le X^{1-\eta}\), every interval \(I'\subseteq I\), and each fixed \(A\),
\[
 \sum_{m\in I',\ d\mid m}(V(m+2)-W(m+2))\ll_{A,\eta}(X/d)L^{-A}.     \tag{3}
\]
To prove the mean version, \(d\) must be \(Z\)-rough for \(R(m)\ne0\). For such a \(d\) expand \(R\) by Bonferroni to order \(2J\) as above. The truncated terms impose \(de\mid m\), with \(e\) squarefree, \(P^+(e)\le Z,\ e\le Z^{2J+1}=X^{o(1)}\) and \((d,e)=1\). Apply [R3, eq. (3)](../../round03/literature/liouville-short-divisor-barrier.md) to \(\lambda(m)W(m+2)\) at modulus \(de\le X^{1-\eta/2}\); the total additional harmonic cost is at most \(\prod_{p\le Z}(1+1/p)\ll L\). The unsigned truncation gap costs at most
\[
 O\left(L\left[\frac Xd \frac{(\sum_{p\le Z}1/p)^{2J+1}}{(2J+1)!}+Z^{2J+1}\right]\right),
\]
absorbed by choosing \(c_A\) and the savings in R3 sufficiently large. The simultaneous Hoeffding bound in R3 §3 still applies, including all intervals and the five specified shells. Thus (3) holds; it also holds for \((V-W)R\) by the same proof with concentration on the deterministic subset \(R\). Summing with any coefficients satisfying the R3 absolute harmonic budget gives its full class of short-divisor conclusions. This is versus **W**, not a claim about genuine primes at moduli up to \(X^{1-\eta}\).

**Adaptive multiplicative observations.** In the same realization,
\[
 \sup_{\substack{f\ {\rm multiplicative}\\|f|\le d_C}}
 \left|\sum_{m\in I} f(m)(V(m+2)-W(m+2))\right|
 \ll_C X\ell^{3(C+1)}/L.                                          \tag{4}
\]
The mean switch costs (1). For the centered fluctuation \(V-U\), separate \(P^+(m)>X/L^B\) with \(B=C^2+8\). Every such \(m=vp\) has \(p\) prime, \(v\le2L^B\), and \(d_C(vp)\le C d_C(v)\). For odd \(v\) use the ordinary prime BV calculation of [R3, eq. (4)](../../round03/literature/liouville-short-divisor-barrier.md), with last prime in the appropriate subinterval of \((X/v,2X/v]\). The modification is that each prime \(2<p'\le w\) dividing \(v\) has no excluded class. This costs a multiplier
\(\prod_{2<p'\mid v}(p'-1)/(p'-2)\ll\log(3v)\ll_B\ell\)
by Mertens. Even \(v\) contribute zero. Thus this region has \(d_C\)-weighted \(W\)-mass \(\ll_{B,C} X\ell^{C+1}/L\), since \(\sum_{v\le2L^B}d_C(v)/v\ll_{B,C}\ell^C\). Its weighted \(V\)-mass has that order with probability tending to one, as for (1).

On the remaining \(m\)'s the parameters \(f(p^j)/d_C(p^j)\) lie in unit discs with at most \(O(X/L^B+\sqrt X L)\) coordinates: the primes are \(\le X/L^B\) and higher powers are \(\le2X\). Choose a net of mesh \(L^{-C-6}\) in each disc. Telescoping products shows a net error \(\ll d_C(m)L^{-C-5}\) per argument, so the total after multiplying by \(O(L)\) and summing is \(O_C(X/L^5)\). For each fixed net point the Hoeffding bound in §2 at \(X/L^2\) applies to both real and imaginary parts with a changed constant. The log cardinality \(O_C((X/L^B+\sqrt X L)\ell)=o(X/L^{C^2+5})\) permits the union bound. This proves (4) simultaneously, **not** by choosing a new table for each \(f\). The same proof allows arbitrary interval endpoints at an additional polynomial cost in the union bound. It does not assert (4) for all nonmultiplicative tests.

**Marked bilinear observations.** Write \(A_0=\exp(\ell^2)\). For any fixed \(A>0\) the full model permits, simultaneously for arbitrary complex \(|\xi|,|\gamma|\le1\),
\[
 \sum_{m\in I} (V-W)(m+2)\sum_{\substack{ah=m\\ A_0\le a\le Z}}\xi(a)\gamma(h)
       \ll_A X L^{-A}.                                             \tag{5}
\]
The mean switch vanishes on this support: \(a>1\) supplies a prime factor \(\le Z\). For the centered fluctuations there are \(\le Z+2X/A_0=X/L^{\omega(1)}\) coordinates, so a mesh \(X^{-2}\) costs log cardinality \(\ll L(Z+2X/A_0)\); the numerical error is \(O(X^{-2}L\sum_{m\le2X}\tau(m))=o(1)\). The weights at a fixed net point are bounded by \(\tau(m)\), hence the probability of exceeding \(X/L^A\) is \(\ll\exp(-c X/L^{2A+5})\), enough after the union bound. One may even let \(A\) increase sufficiently slowly, e.g. \(A=\sqrt{\ell}\). The comparison (5) is not stated when both factors exceed \(Z\).

## 4. The hybrid: exact retention outside the switch and signed AP weights

For the edit, the two outputs on any product \(m=ah\) with \(2\le a\le Z\) **agree exactly with true labels**, independent of the weight or norm. In particular this holds with adaptive cofactor signs. Identity (2) is also relative to the true labels. We do not claim (3) for the edit over all large moduli. Instead we can prove, for \(k=2,3\) with \(\theta_2=4/7,\theta_3=5/8\), fixed \(\delta>0\), and a \(k\)-fold well-factorable \(b\) of level \(D\le X^{\theta_k-\delta}\), that
\[
 \sum_{m\in I}(V_{\rm edit}-\theta)(m+2)\sum_{d\mid m}b(d)
          \ll_{A,\delta} X L^{-A}.                                  \tag{6}
\]
The \((V-W)R\) part is covered by (3). For \((W-\theta)R\), require \(P^-(d)>Z\) first. This twist is completely multiplicative and preserves factorability. Expand \(R\) by the same bounded-order inclusion-exclusion. Its unsigned gap after summing over \(d\) is
\[
 \ll L\left[X(1+\log D)\frac{(\sum_{p\le Z}1/p)^{2J+1}}{(2J+1)!}
                    +D Z^{2J+1}\right]\ll_A X L^{-A}.
\]
Indeed the moduli \(d,e\) in that sum are coprime. The new coefficients are the convolution of the twisted \(b\) with the 1-bounded signed truncated \(e\)-sequence of level \(E=Z^{2J+1}=X^{o(1)}\), all of whose primes are \(\le Z\). One may raise \(D\) to \(X^{\theta_k-\delta'}\) for fixed \(0<\delta'\le\min(\delta,\theta_k/2)\): any split of a larger level admits coordinatewise smaller capacities with product the original level. For any split of this raised level times \(E\), the largest slot is \(\ge E\). Divide that capacity by \(E\), split the twisted \(b\), and convolve the \(e\)-sequence into that slot. Each split factor of \(b\) has been restricted to \(Z\)-rough numbers; the \(e\)-support is \(Z\)-smooth. Their convolution is 1-bounded by unique factorization. Therefore the new coefficient is genuinely \(k\)-fold well-factorable at a level with fixed slack. Apply the exact signed AP inputs in [R3 §§1--3](../../round03/literature/factorable-quotient-moment.md) in residue \(+2\). The \(W\) main term differs from the true \(\theta\) main term by \(O_A(XL^{-A})\) after summing: the omitted Euler factors cost \(O(X L^2/w)\) by summing over \(\ell'>w,\ \ell'\mid de\), and the CRT rounding error costs \((DE)X^{o(1)}\). This proves (6). It implies the corresponding prime-slope first and second moment conclusions by the same largest-slot sign insertion and row supremum as in R3. A fixed slack is essential.

## 5. Precisely which recent comparisons this addresses

Read [Hughes, arXiv:2612.15815v1, §§1--2](https://arxiv.org/html/2612.15815v1#S1), here **only** at \((\mathfrak a,\nu)=(1,-2)\), at one common \(w=\exp(L^{1/3})\), in dyadic intervals (bounded endpoint shifts are negligible). No correctness assumption on that preprint is needed to construct either table.

* Thm. 3 compares the log-prime labels and \(W\) against all 1-bounded multiplicative \(f(m)\), even varying with the scale, with error \(O_\epsilon(X L^{-1/2+\epsilon})\). Thm. 5 with \(|f|\le d_C\) allows \(O_{C,\epsilon}(X L^{C(1/2+\epsilon)-1})\). Equation (4) is within both tolerances. Equation (2) preserves their bounds **if** they hold for true primes.
* In Thm. 7 the advertised tolerance is \(X L^{-1-\delta/2+\epsilon}\exp(\sum_{p\le X}F(p)/p)\) where \(|f|\le F\le d_C\) and the prime harmonic lower condition (1.1) holds. Applying (1.1) from 2 to \(X\) shows the tolerance is \(\gg_{C,E_0} X L^{-1+\delta/2+\epsilon}\). For every fixed \(\epsilon>0\), (2) and (4) fit even its smallest \(\delta=0\) scale. Letting \(\epsilon\) go to zero as a function of \(X\) is not licensed.
* In the standard-start marked estimate [§2, (2.1)--(2.2)](https://arxiv.org/html/2612.15815v1#S2), a product \(a\) of a fixed positive number of marked primes has \(\log a\ge L^\kappa\) and \(\log a\ll L^\vartheta\) for fixed \(0<\kappa<\vartheta<1/2\). These \(a\)'s lie in \([A_0,Z]\) eventually. The full model meets (5), and the edit changes **none** of these labels. This addresses the shifted-prime part, not an independent assertion about the Möbius function. Proper prime powers, if used instead of log-prime labels, cost \(X^{1/2+o(1)}\) under the divisor-bounded tests above.
* These arguments do **not** claim a universal prime simulator, all shifts simultaneously, an exact identity of \(\Lambda\) with a divisor expansion, or all moments involving \(m+2\)'s large factors. A test targeting two fixed-power factors of \(m\), a weighted multiplicative discrepancy genuinely below the \(X/L\) scale, or true extra information on the output's factorization can distinguish these models. Matching these particular inequalities is not proof of a result for any true prime correlation.

**Bottom line:** merely combining short-divisor estimates, the standard marked bilinear family and present global multiplicative error tolerances cannot force the desired fixed-power shell upper bound. A different, genuinely arithmetic input remains needed.
