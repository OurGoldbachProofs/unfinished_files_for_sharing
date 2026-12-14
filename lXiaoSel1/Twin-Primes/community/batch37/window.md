# A common quotient: removing two short divisor sums at once

**Local paper result, fixed +2.** The rows, the sign, the prime indicator on each quotient and the scale are those of [B36](../batch36/coupled.md). We treat one fixed box of positive logarithmic width. We can pay a mixed term with one actual prime indicator at log-power precision and move the divisor cutoff farther by a Gram argument. We do **not** bound the remaining signed long-long term by the B36 budget. Inputs: classical Bombieri–Vinogradov (in the maximal form used in [R97g §3](../../round97/lead/recursive.md)), Siegel–Walfisz, Mertens and the classical prime number theorem, including the Möbius form with arbitrary fixed log saving. No hypothesis on pairs of primes is used.

## 1. One box, one coupled form

Let \(X\) tend to infinity through the positive integers, \(L=\log X,\ Z=\lfloor L\rfloor\), \(H=\mathfrak S_2 X/L^2\) with \(\mathfrak S_2=2\prod_{\ell>2\ {\rm prime}}(1-(\ell-1)^{-2})\).
Take **primes**
\[
 X^{.15}<p,p'\le X^{.16},\qquad X^{.015}<r,r'\le X^{.02}.
\]
These are subsets of the B36 ranges for all sufficiently large X. For a positive integer s with \((s,6)=1\), the row \((p,r)\) occurs precisely if
\[
 X<pq=rs-2\le2X,\qquad q=(rs-2)/p\in\mathbb Z .
\]
Use \(q'=(r's-2)/p'\) on a second row. No prime test is applied to s. Use the original lower weight \(\omega_{pr}=\alpha_p\,2\log r/\log(2X+2)\), where \(\alpha_p=\inf_{X\le y\le2X}w(\log_y p)\). In this box \(w(t)=4t-8t^2\) for all sufficiently large X. Write
\[
 {\cal C}(A,B)=\sum_{(s,6)=1}s
   \sum_{(p,r),(p',r')\ {\rm at}\ s}^{*}
          \omega_{pr}\omega_{p'r'} A(q) B(q') .
\]
Pairs are ordered, \(p\ne p',\ |r-r'|>\sqrt{X/s}\); the other two cross-equalities are excluded already by the box. The functions we need are
\[
 \begin{split}
 P(v)&=1_{\mathbb P}(v),\qquad
 R(v)=\frac1{\log v}\sum_{d\le Z}\frac{\mu(d)c_d(v)}{\phi(d)},
 \qquad c_d(v)=\sum_{j\mid(d,v)}j\mu(d/j),\\
 T_D(v)&=\frac1{\log v}\sum_{d\mid v,\ d\le D}\mu(d)\log(v/d),
 \qquad B_D(v)=\frac1{\log v}\sum_{d\mid v,\ d>D}\mu(d)\log(v/d).
 \end{split}
\]
Our R includes the logarithmic denominator. The two cutoffs are \(D_0=X^{.23},\ D_1=X^{.329}\). We prove
\[
 \boxed{\quad {\cal C}(P-R,P-R)
    ={\cal C}(P,P)-{\cal M}_X+o(H^2)
    ={\cal C}(B_{D_1},B_{D_1})+o(H^2).\quad}                  \tag{1}
\]
Equivalently the actual prime-prime term on the **two q legs** has a lower estimate
\[
             {\cal C}(P,P)\ge {\cal M}_X-o(H^2),             \tag{2}
\]
with a nonnegative residual, up to \(o(H^2)\), equal to the last form in (1). The explicit main term below has size \(X^2/L^3\asymp L H^2\); discarding errors merely little-oh of that size would not suffice. In particular replacing it by its leading asymptotic alone in (2) is not justified.

Here is the main term, which keeps the curved endpoints and the logarithms. For each pair of distinct labels on each axis let \(J\) be the real interval of s satisfying \(X<rs-2,r's-2\le2X\) (both entries in \((X,2X]\)) and \(s(r-r')^2>X\). Use the real functions q and q' of s in the integral. Set \(\Delta=r-r'\). Define
\[
 \begin{split}
 g_\ell&=
 \begin{cases}
 0&\ell=2,p,r',\\
 1_{3\nmid\Delta}&\ell=3,\\
 1/\ell&\ell=r,p',\\
 1_{\ell\nmid\Delta}/(\ell-1)&\text{otherwise},
 \end{cases}\qquad
 k_\ell=\frac{1-\ell g_\ell}{\ell-1},\\
 A_0&=\frac{rp'}{2(r-1)(p'-1)},\qquad
 K=A_0\prod_\ell(1+k_\ell),\\
 {\cal M}_X
  &=\sum_{p\ne p',\,r\ne r'}
     \frac{\omega_{pr}\omega_{p'r'}}{pp'} K
      \int_J\frac{s\,ds}{\log q\,\log q'} .                    \tag{3}
 \end{split}
\]
Products indexed by \(\ell\) are over primes. They converge absolutely, allowing a zero factor at 3. We write \(\mathcal E\) for any error \(O_A(X^2L^{-A})\) for every fixed \(A>0\). In particular this is \(o(H^2)\).

## 2. One leg is still a true prime

We claim
\[
                 {\cal C}(P,T_{D_0})={\cal M}_X+\mathcal E.  \tag{4}
\]
Fix the four labels. Using q as variable, the condition \(d\mid q'\) with both rows integral amounts to
\[
                pr'q\equiv2(r-r')\pmod {rp'd}.
\]
Also impose \((s,6)=1\). When d is squarefree and divisible by p or r', the class is empty: \(|\Delta|<p\) and \(r'\nmid\Delta\). Otherwise the displayed congruence defines a single class; divisibility by r or p' in d is allowed, using the lifted modulus. At 6 the prime q is odd, and exactly one of its two unit classes modulo 3 is compatible with s being a unit. Thus we need at most one unit class modulo \([6,rp'd]_{\rm lcm}\). A nonunit class contains no such prime q, since the modulus is smaller than q.

For \(d=1\) the predicted prime density per ds, using \(dq=r\,ds/p\), is \(A_0/(pp'\log q)\). Adding \(\ell\mid d\) multiplies it by \(g_\ell\). Indeed if \(\ell=2\) the new condition is impossible. At 3, the one admissible s-class has \(rs\not\equiv2\bmod3\), so \(r's\equiv2\bmod3\) holds precisely when \(3\nmid\Delta\). Lifting r or p' costs \(1/\ell\); at an ordinary new prime the class is a unit precisely when \(\ell\nmid\Delta\). Costs multiply. In particular replacing this computation by \(1/\phi(d)\) for every d is not valid.

To sum actual errors, take dyads \(p\asymp P_0,\ r\asymp r'\asymp R_0\), with \(Q=X/P_0\). The two r-labels must be within a bounded factor by the common interval. At \(d\le D_0\), the modulus is \(O(X^{.41})\), whereas \(Q\gg X^{.84}\). For fixed \(p,r'\) each modulus has \(O(1)\) preimages \((r,p',d)\): its prime divisors exceeding \(X^{.015}\) are bounded in number and the lcm with 6 costs at most four possibilities. Bombieri–Vinogradov for the prime-counting function, maximal in endpoint up to \(3Q\) and in reduced class, therefore costs \(O_A(QL^{-A})\) for these fixed labels. The weight \(s\log(q'/d)/\log q'\) has supremum plus variation \(O(X/R_0)\) on J. Multiplying by this, the \(O(P_0R_0)\) free choices, and the log-power number of dyad boxes gives \(\mathcal E\) by partial summation. The same proof works for fixed log-power losses and applies to R by expanding its divisibility conditions.

For \(g(d)=\prod_{\ell\mid d}g_\ell\) on squarefree d, we need to evaluate
\[
          \sum_{d\le D_0}\mu(d)g(d)\log(q'/d)
                       =\prod_\ell(1+k_\ell)+O_A(L^{-A}).            \tag{5}
\]
Factor \(\mu g=(\mu(n)/n)*j\) by divisor convolution. The local coefficients are \(j(\ell^a)=(1-\ell g_\ell)\ell^{-a}\) for \(a\ge1\). Thus \(\sum j=\prod(1+k_\ell)\). Justification of the uniform truncation, also used below, follows at the end of §3. This proves (4), keeping the logarithm in its true place.

## 3. A longer simultaneous cutoff by the Gram form

For **either** cutoff \(D,D'\in\{D_0,D_1\}\), we have
\[
                   {\cal C}(T_D,T_{D'})={\cal M}_X+\mathcal E.        \tag{6}
\]
For given distinct labels, integral q and q' select one s-class modulo \(pp'\); its fraction also coprime to 6 is \(1/3\). On this base class with the two allowed residues modulo 6, let \(a_\ell,b_\ell,c_\ell^*\) be the local proportions that \(\ell\mid q,\ \ell\mid q'\), or both, respectively. The following table uses uniform lifts at the label primes.

| prime | \(a_\ell\) | \(b_\ell\) | \(c_\ell^*\) |
|---|---:|---:|---:|
| 2 | 0 | 0 | 0 |
| 3 | \(1/2\) | \(1/2\) | \(1_{3\mid\Delta}/2\) |
| p or r' | \(1/\ell\) | 0 | 0 |
| r or p' | 0 | \(1/\ell\) | 0 |
| other | \(1/\ell\) | \(1/\ell\) | \(1_{\ell\mid\Delta}/\ell\) |

At p, q is uniform by lifting the s-class modulo \(p^2\), and q' cannot vanish since \(p\nmid\Delta\). At r', q' has nonzero constant residue and q is uniform. The opposite two cases follow by interchange. This verifies the exceptional lines. For the others the two possible roots meet just when \(\ell\mid\Delta\).

For squarefree \(d,e\), the extra conditions \(d\mid q,e\mid q'\) select at most two classes modulo \([pd,p'e,6]_{\rm lcm}\) by CRT, possibly none. Their density is \(1/(3pp')\) times the products read from the table. Replacing these classes by integrals costs \(O(X/R_0)\) per pair of divisors by bounded variation. Over all labels and divisors, this costs
\[
       \ll L^{O(1)} X\,(X^{.16})^2 X^{.02}D_1^2
          \le X^{1.998} L^{O(1)} .
\]
This is the source of the extra range: the endpoint cost depends on \(DD'\), not on the primality of a quotient.

The two-variable generating factor of the signed squarefree coefficients at \(\ell\) is
\(1-a_\ell z-b_\ell w+c_\ell^*zw\). Divide it by \((1-z/\ell)(1-w/\ell)\) to get the series of \(j(d,e)\). This extracts one \(\mu(n)/n\) in each coordinate. At an ordinary prime all nonconstant coefficients vanish except
\[
          j(\ell^i,\ell^j)=(\ell 1_{\ell\mid\Delta}-1)\ell^{-i-j},
                      \qquad i,j\ge1 .
\]
The local factors at 1 satisfy
\[
 \frac13\prod_\ell
   \frac{1-a_\ell-b_\ell+c_\ell^*}{(1-1/\ell)^2}
 = A_0\prod_\ell(1+k_\ell)=K .
\]
Indeed \(\frac13\prod(1-a_\ell)/(1-1/\ell)=A_0\) and
\((b_\ell-c_\ell^*)/(1-a_\ell)=g_\ell\). This explains the symmetry in (3).

**Uniform tails for (5) and (6).** In both the single and the double convolution the absolute sum of j is \(O(L^{C})\) for an absolute C. With weight \(d^{1/8}\) or \((de)^{1/8}\), respectively, the absolute sum is at most \(\exp(O(L^{1/4}))\). In fact outside primes dividing \(6prp'r'\Delta\) the local tails with this weight are \(O(\ell^{-7/4})\); on exceptional primes they are \(O(\ell^{-3/4})\), or \(O(1/\ell)\) without the weight. The exceptional set has \(O(L)\) elements, so summing by their increasing indices proves both claims. Thus discarded j-indices exceeding \(X^{.10}\) in either coordinate have exponentially small total even against fixed powers of L. The remaining one-variable factors have the form
\[
  \sum_{n\le Y}\frac{\mu(n)}n\log(B/n)=1+O_A(L^{-A}),
  \qquad Y\ge X^{.13},\quad 1\le B\le3X ,
\]
where \(Y=D/d,\ B=q/d\), or the primed version. This follows from
\(\sum_{n\le Y}\mu(n)/n=O_A((\log Y)^{-A})\) and
\(\sum_{n\le Y}\mu(n)\log n/n=-1+O_A((\log Y)^{-A})\)
by the classical Möbius prime number theorem and \((1/\zeta)'(1)=1\). Even on discarded indices with nonempty inner sums the crude cost is \(O(L^2)\) per axis. Apply these bounds before extracting the denominators \(\log q,\log q'\). The outside sum of the nonnegative integration weights in (3), without K, is \(O(X^2/L^3)\): on \(s\asymp X/R_0\) there are \(O(R_0/L)\) primes for each r-axis, and the two p-harmonic sums are bounded. This finishes both truncations.

**Passing back to the true prime.** Restore the star exclusions to form
\[
 {\cal G}(A,B)=\sum_{(s,6)=1}s
      \left(\sum_{(p,r)\ {\rm at}\ s}\omega_{pr}A(q)\right)
      \left(\sum_{(p',r')\ {\rm at}\ s}\omega_{p'r'}B(q')\right).
\]
For every function used here, \(|A(v)|\le X^{o(1)}\) by the divisor bound. For fixed s, \(U=X/s\gg X^{.015}\), \(U<r\le3U\). At most seven p can divide a single \(rs-2\). Thus there are \(O(U)\) rows, and at most \(O(\sqrt U+1+U X^{-.15})\) partners per row omitted by the star (near r, or \(sr'\equiv2\bmod p\)). The total absolute restoration cost is \(O(X^{2-.0075+o(1)})\). By (6) and bilinearity
\[
   {\cal G}(T_{D_1}-T_{D_0},T_{D_1}-T_{D_0})=\mathcal E .
\]
Since \({\cal G}(P,P)\ll X^2 L\) even by integer counting, Cauchy and restoration give
\[
                    {\cal C}(P,T_{D_1})={\cal M}_X+\mathcal E .      \tag{7}
\]
This is not Bombieri–Vinogradov at modulus \(X^{.509}\); it is a statement about the mixed form only.

## 4. The log cutoff in the original model cannot be neglected

We now prove
\[
          {\cal C}(P,R)={\cal C}(R,R)={\cal M}_X+o(H^2),              \tag{8}
\]
where each equality means equality up to the indicated error. The loss here is not covered by an arbitrary power of L. We need cancellation between r-labels even just to justify the short Ramanujan model used in B36.

With a true q on the first leg, §2 gives in place of K the factor
\(A_0\sum_{e\le Z,\ \mu^2(e)=1}\prod_{\ell\mid e} k_\ell\).
This follows by expanding each \(c_\ell(q')=\ell 1_{\ell\mid q'}-1\). The coefficients and number of expansions cost at most fixed powers of L. For the R,R term average the two Ramanujan sums by CRT on the same s lattice as in §3. The total incomplete-period errors are negligible: the two denominators are at most Z, with only log-power costs. No label prime divides either denominator. For each prime \(\ell>3\) present in just one denominator the mean is zero; if in both, the factor including its two coefficients is
\[
                  h_\ell(\Delta)=\frac{\ell 1_{\ell\mid\Delta}-1}{(\ell-1)^2}.
\]
Hence both denominators have the same part f coprime to 6. For \(f\le Z/6\) all choices of the two factors dividing 6 occur. Their sum, including the \(1/3\) density of s, gives
\(B_6(\Delta)=(3/2)1_{3\mid\Delta}\):
on units s modulo 6, each complete small factor is \(3\,1_{(q,6)=1}\) or \(3\,1_{(q',6)=1}\), and both tests hold on exactly one residue out of six if \(3\mid\Delta\), none otherwise.

Except for \(O(X^{-.015}L^C)\) at each set of labels, the full factor K is
\[
           B_6(\Delta)
             \sum_{\substack{f\ge1,\ (f,6)=1\\\mu^2(f)=1}}h_f(\Delta),
             \qquad h_f=\prod_{\ell\mid f}h_\ell .                   \tag{9}
\]
Indeed none of the four labels divides \(\Delta\), and changing their factors and dropping \(rp'/((r-1)(p'-1))\) incurs only this error, since the absolute product is \(O(L^C)\). The same simplification applies to the P,R local sum. Its part \(f\le Z/6\) now agrees, since \((1+k_2)(1+k_3)/2=B_6\). Thus in both cases the only discrepancy left to integrate is a sum over \(f>Z/6\) with coefficients multiplying \(h_f\) bounded by an absolute constant and depending only on f, Z and the residues of \(r,r'\bmod3\).

**Large tail.** Fix s and \(U=X/s\). Even over integer \(r,r'\in(U,3U]\), excluding equality,
\[
       \sum_{r,r'} |h_f(r-r')|
            \ll U^2\tau(f)/\phi(f)^2 .
\]
Indeed the numerator is at most \((f,\Delta)\); for each fixed r there are \(O(U/j)\) nonzero differences divisible by \(j\mid f\). Therefore \(f>L^{12}\) costs
\[
       \ll (X^2/L)\sum_{f>L^{12}}\tau(f)/\phi(f)^2=o(H^2)
\]
after the two log denominators, bounded prime harmonic sums and integration of \(sU^2\). Here \(\tau(f),f/\phi(f)\ll_\epsilon f^\epsilon\).

**Middle tail.** For \(Z/6<f\le L^{12}\) fix s, p, p' and prime r. Sum over prime r' in the allowed interval with the central gap removed. The interval comprises at most two pieces with endpoints comparable to U. Its weight \(2\log r'/(\log(2X+2)\log q')\) has supremum and total variation \(O(1/L)\). Siegel–Walfisz modulo \(3f\), with partial summation, allows the uniform mean over units with total error \(\mathcal E\); the number of moduli and classes is polynomial in L and \(U\gg X^{.015}\). At each \(\ell\mid f\), conditional on \(r'\bmod 3\), the chance of equality to r modulo \(\ell\) is \(1/(\ell-1)\). Thus
\[
       \mathbb E_{\rm units} h_\ell
          =\frac1{(\ell-1)^3},\qquad
       \mathbb E_{\rm units} h_f=\phi(f)^{-3}.
\]
CRT gives independence across these primes, not a heuristic for the actual labels. The contribution left is
\[
       \ll \frac{X^2}{L^3}\sum_{f>Z/6}\phi(f)^{-3}
          \ll_\epsilon \frac{X^2}{L^{5-\epsilon}}=o(H^2).
\]
The \(L^{-3}\) here uses the prime count on both r-axes (after averaging the second one, integrate \(dr'/\log r'\)); the s-integral contributes one log. Taking absolute values before that modular averaging does not give this argument. This proves (8).

For scale, \(K=0\) when \(3\nmid\Delta\); otherwise K is bounded below by a positive constant since the ordinary factors are at least \(1-(\ell-1)^{-2}\). Use two disjoint interior subbands for the p-axes, \(X^{.016}<U<X^{.019}\), and two disjoint subintervals of \((1.1U,1.9U)\) of length \(.1U\) separated by \(.1U\) for r and r', both in one fixed unit class modulo 3. PNT and Mertens in (3) give \({\cal M}_X\gg X^2/L^3\). For the upper bound, apply the same large-tail estimate and the same modular averaging to (9) over **all** \(f\le L^{12}\); the convergent sum of \(\phi(f)^{-3}\) gives \({\cal M}_X\ll X^2/L^3\).

## 5. What has and has not disappeared

By (6)–(8),
\[
 {\cal C}(P-R,P-R)
      ={\cal C}(P,P)-{\cal M}_X+o(H^2)
      ={\cal C}(P-T_{D_1},P-T_{D_1})+o(H^2).
\]
The exact divisor identity \(T_D+B_D=\Lambda/\log\) agrees with P except on proper prime powers. If q is such a power, there are \(O(X^{.16+.425}L)\) choices of \((p,q)\) by size. Each determines \(pq+2\), and there are \(O(1)\) possible prime r dividing it in the box. This fixes s; there are \(O(X^{.02})\) partners. At weight \(O(X^{1+o(1)})\) the cost is negligible even with either divisor function on the other leg. Thus (1) follows. The restored Gram form is nonnegative, proving (2).

This test has removed a genuine part of the distribution problem. With q **still prime**, increasing the divisor cutoff on the other leg from .23 to .329 costs \(\mathcal E\). In the final remainder \(B_{D_1}(q)\) is exactly zero at primes q; no prime indicator is needed to evaluate either remainder. Both p and r, and both primed labels, are still genuine primes. On a product \(q=uv\) of two different primes \(u<v\) the remainder is \(-\log_q u\) if \(u\le D_1\), and \(-1\) otherwise, since \(D_1^2<q\). On integers with more factors it can have the opposite sign. For instance if three distinct primes have log-X exponents near .28 and their product has exponent in \((.84,.85)\), every singleton is below the cutoff and every pair above. The remainder then equals \(+1\). These arithmetic identities are not claims about their respective masses at a shared s. A nonnegative sieve for the long factors would not preserve this cancellation.

**Cutoffs and stopping test.** For a cutoff \(X^\delta\) the direct BV calculation requires \(.02+.16+\delta<.42\) in the worst cell. The Gram transfer instead requires \(.02+.32+2\delta<1\); the direct endpoint estimate at \(\delta=.33\) no longer has any power margin. These are limits of the estimates used here, not impossibility results. An estimate \( {\cal C}(B_{D_1},B_{D_1})=o(H^2)\) would remove this box from B36 in the weighted s-norm. More generally a limsup of this form divided by \(H^2\) at most \(\epsilon^2\) spends at most \(\epsilon\) in the normalized norm. Bounds for the rest of B36 would have to fit the **remaining norm**, not the difference of variance budgets, unless cross terms are separately estimated. We have no such bound even for the retained box. Conversely a fixed positive lower bound along a subsequence for its normalized long-long form excludes a negligible-box claim there, not the four-prime target.

The [finite checks](window_check.py) test local factors, signs and index conventions only. No finite run supplies this last estimate.
