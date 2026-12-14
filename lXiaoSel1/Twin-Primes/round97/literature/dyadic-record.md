# R97-L36 · True prime moduli at the square root, arbitrary subpower records

**Status and tools.** Use the fixed-width positive packets of [LD57 §1](../long-divisors/nested.md), their common-output tag extension [R97r-U (2)](../repository/nested-tags.md), and [LD61 (2),(5)–(7)](../long-divisors/dispersion.md). The latter uses Drappeau on an unweighted modulus interval for the *excess*, not for the prime indicator. We also use the elementary block and two-root estimates of [R97s §2](../lead/hyperbola.md). This is a specialization with a dyadic gain for **prime moduli** and moving endpoints. All packet/dispersion parameters are fixed before X tends to infinity. The result allows any subpower Y with no rate, in contrast to [L35](positive-record.md), and does not use Hughes.

## 1. Quantifiers

Let \(h=\pm2\) be fixed, \(L=\log X,\ H=\mathfrak S_2X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\). For \(2\le Y\) and a positive odd Y-smooth b, define
\[
 S_Y(n)=\prod_{p\le Y}p^{v_p(n)},\qquad
 \pi_Y(b)=\frac1{\phi(b)}\prod_{2<p\le Y}
                   \left(1-\frac{\phi(b)}{\phi(bp)}\right).
\]
This is a probability distribution on b: independently at each odd \(p\le Y\), the probability of exponent \(\ge j\) is \(1/\phi(p^j)\) for \(j\ge1\). Write \(P\) for the prime indicator, \(M(t)=\sum_{X<n\le t}P(n+h)\), and for a prime d define
\[
  B_Y(b,d;t)=\sum_{X<n\le t,\ d\mid n} 1_{S_Y(n)=b}P(n+h),\qquad
  E_Y(b,d)=\sup_{X\le t\le2X}
       \left|B_Y(b,d;t)-\frac{\pi_Y(b)}{\phi(d)}M(t)\right|.
\]
Fix any \(Y=X^{o(1)},\ D=X^{1/2+o(1)}\) with \(Y\ge2\). We have
\[
 \boxed{\frac1H\sum_b\sum_{D<d\le2D,\ d\ {\rm prime}}E_Y(b,d)=o(1),\qquad
 \frac1H\sum_{D<d\le2D,\ d\ {\rm prime}}E_Y(1,d)=o(\pi_Y(1)).}         \tag{1}
\]
In particular if \(Y\to\infty\), the *unweighted true* count on the empty record in this dyad (with d a prime divisor, not necessarily the largest) is
\((2e^{-\gamma}\log 2+o(1)) H/\log Y\) by PNT and Mertens. There is no restriction on how the outer endpoint is selected for each d and b. This is an aggregate TV estimate, **not** a relative estimate for each modulus. It gives neither a Möbius sign on the remaining factor nor a prime conclusion for that factor.

Here is a fixed-width form. There are small absolute \(a,c_0>0\) such that for fixed \(0<c<c_0,\ Z=X^c\), for each \(s\le X^a\) odd Z-smooth, allow a dyadic interval \(\mathcal D_s\) of positive primes in \([X^{1/2-c},X^{1/2+c}]\) (or any subinterval of such a dyad), and \(0\le g_s\le L^B\tau(s)^B\) for fixed B. Then, writing \(b_s=\log_Xs\), for arbitrary fixed A
\[
 \boxed{\frac1H\sum_{s\le X^a}g_s\sum_{d\in\mathcal D_s} E_Z(s,d)
   \ll \sum_{s\le X^a}g_s\pi_Z(s)(c+b_s)^2+O_{A,B,c}(L^{-A}).}         \tag{2}
\]
The first constant is absolute once the indicated input constants are fixed. Primality is used twice: in the actual output \(P(n+h)\), and in the thin family d. Do not replace d by a free integer on the left.

## 2. Packet comparison with the extra harmonic factor

For s in the i-th band \(i=\lfloor b_s/c\rfloor\), use
\[
  N=\lfloor a/(16c)\rfloor,\qquad
  \Delta_j=(i+2+4j+6)c,\qquad
  F_j=F_{\Delta_j}=P+6E_{4,\Delta_j}+36E_{5,\Delta_j}+150E_{6,\Delta_j}
                    \quad(1\le j\le N).
\]
Choose a so \(3a\) is allowed in LD57 and \(a\le\rho/100\) with \(\rho\) as in LD61 §4; choose \(c_0\) much smaller than a. In particular \(N\ge2,\ \Delta_j<3a\). Write \(G_j=F_j-P\). These are pointwise nonnegative and nested; \((L/X)\sum_{m\sim X} G_j(m)\ll\Delta_j^2\) for X sufficiently large. Each \(F_j\) has absolute distribution to \(X^{.5+\Delta_j}\) with any fixed log saving. Also \(F_{j+1}-F_j\) has this at **width \(\Delta_j\)** by subtraction. We can restrict to any of a common list of \(L^{O(1)}\) intervals on the output m: this is R97r-U §2 (2) applied to the one-prime tag \(1_{\log_Xm\le u}\). Its replacement on a wall is precisely the same tag times the corresponding numerical coefficient (the merged exponent is the full sum). Thus this use needs no distribution of a new truncated packet. Use finite ordinary sums for the main coefficients throughout; dropping a coprimality restriction costs a power since all output prime factors exceed \(X^{.165}\). The shifted endpoints affect \(O(1)\) integers before weighting by divisor powers.

For \(n=sdk\), use on odd k the upper \(U_j\) and lower \(L_j=U_j-V'_j\) of R97s §2 for \(I(k)=1_{P^-(k)>Z}\). On integers and under the independent model we have
\[
 L_j\le I\le U_j,\quad U_j,V'_j\ge0,\quad
 {\bf E}V'_j\le B_j V_s,\quad B_j\le(C/j)^{2j},\quad V_s=\phi(s)\pi_Z(s).
\]
The divisor e in these polynomials is odd squarefree, supported up to \(X^{(4j+6)c}\), with coefficient of modulus at most 1; \(\phi(sd)/\phi(sde)\) is the exact product of its hit probabilities even when \((s,e)>1\). As \(d>Z\), \(S_Z(n)=s\) is equivalent to I on this row. The two bounds
\[
 L_N F_N-\sum_{j<N}U_j(F_{j+1}-F_j)
    \le I F_1\le
 U_N F_N-\sum_{j<N}L_j(F_{j+1}-F_j)
\]
hold with all output arguments \(n+h\). The total modulus \(sde\) fits the corresponding width. For a fixed endpoint the absolute distribution therefore evaluates the two sides up to any log-power saving after summing rows and weights. Indeed each modulus has at most a divisor power of decompositions, and Cauchy with the crude single-modulus bound \(O(X\tau(q)/q)\) and fixed divisor moments removes these weights. The finitely many i,j at fixed c cost only in the negligible error.

In the normalized scale \(L/X\), the difference of either main coefficient from \(\pi_Z(s)L M(t)/(X\phi(d))\) is bounded by
\[
 \ll\frac{\pi_Z(s)}{\phi(d)}
       \left(B_N+\sum_{j<N}B_j\Delta_{j+1}^2+\Delta_1^2\right)
 \ll\frac{\pi_Z(s)}{\phi(d)}(b_s+c)^2.
\]
The last term covers the absolute ordinary mean of \(G_1\) over any subinterval by its nonnegative full total. Use a grid of \(L^{C'}\) equal endpoint intervals with \(C'\) sufficiently large in terms of A,B. Sum absolute errors over grid points, but take the **maximum**, not the sum, of the displayed main bounds. The true \(IF_1\) and the target \(M(t)\) are increasing. Thus interpolation costs no more than a main increment \(O(L^{1-C'}\pi_Z(s)/\phi(d))\) per row in the same scale. This is harmless since \(\sum_s g_s\pi_Z(s)\ll_B L^{O_B(1)}\). Now
\[
                   \sum_{d\in\mathcal D_s}1/\phi(d)\ll 1/L.
\]
It pays for the conversion from \(L/X\) to \(1/H\). What has been bounded so far is \(I F_1\), not yet \(I P\).

## 3. Removal of the true excess

For this step alone discard all endpoint selections and signs, costing at most the sum of the **full** nonnegative \(I G_1\) terms. Apply [LD61 (5)–(7)](../long-divisors/dispersion.md) with its \(D=1\), taking its free l to extend our prime d to **all odd integers in the same dyad**. This is legitimate after inserting the second nonnegative upper polynomial \(\widetilde U_1(l)\) through \(X^\rho\), which equals 1 on our prime d. The other upper polynomial is \(U_1(k)\) through Z. Only after the enlargement expand both. With the same notation e,f as that proof we have \(r=sef,\ q=l/f\); \(r\le X^{a+10c+10\rho}\), and q lies between \(X^{.5-c-10\rho}\) and \(X^{.5+c}\). The small r and free q thus lie within the LD61 (2) range by the same margin. Each r has at most a divisor power of splittings. Each split selects one q interval, which is allowed; q otherwise remains unweighted. There is no assumption of an estimate for prime q from Drappeau.

On restoring the ordinary main term, the e factor has expectation \(\ll V_s\), even if l now shares small primes with s or e. For endpoints \(T_-<T_+\) of the enlarged dyad, LD61's proof of (7) gives
\[
  \sum_{T_-<l\le T_+,\ l\ {\rm odd}}\widetilde U_1(l)/\phi(l)
       \ll_\rho \frac{\log(T_+/T_-)}{L}+O(X^{-.05})
       \ll_\rho 1/L .
\]
Indeed its odd harmonic constant is multiplied by a product with hit probabilities \(p/(p^2-p+1)\); the expected upper polynomial is \(O(1/(\rho L))\), and the \(O(X^{-.1})\) remainder per \(f\le X^{10\rho}\) is harmless. This retains the dyadic gain on the **excess** as well. Using \(\phi(sl)\ge\phi(s)\phi(l)\) and \((L/X)\sum G_1\ll\Delta_1^2\) proves exactly the additional cost in (2).

## 4. All records and arbitrary subpowers

First fix c, keep a common d dyad, and take \(Y\le Z\). Reading \(S_Y(n)\) from \(S_Z(n)\) is deterministic, and the model has the exact same marginal. For all records take no conditioning; for the second assertion of (1) condition on \(S_Y=1\). Let \(p_0=1\) or \(\pi_Y(1)\), respectively. Under either model choice
\[
 {\bf E}[(c+\log_X S_Z)^2\mid\text{condition}]\ll c^2,\qquad
 {\bf P}(S_Z>X^a\mid\text{condition})\ll e^{-a/c}.
\]
For large X use the tilt \(S_Z^{1/\log Z}\). Each surviving prime p has local expectation \(1+O((\log p)/(p\log Z))\) by the geometric exponent law, so the whole product is bounded by Mertens. Conditioning on no earlier primes can only decrease it.

For \(S_Z>X^a\) take the first product s of the prime factors \(\le Z\), **in increasing order with multiplicities**, that crosses \(X^a\). Then \(s\le X^{a+c}\) and \(p=P^+(s)\le Z\). This event as a fixed s requires \(s\mid n\) and no further prime \(<p\) in \(n/s\), but does not forbid more copies of p. Its model probability is exactly
\[
                  \frac1{\phi(s)}
                  \prod_{2<q<p}\left(1-\phi(s)/\phi(sq)\right).
\]
The conditional restriction, if used, just requires all selected primes to exceed Y. These disjoint first products therefore sum to at most \(O(p_0 e^{-a/c})\). For the true count with d attached, repeat the elementary upper bound of R97s (2) with input cutoff just below p and integer multiplier sd: \(sd<X^{.56}\), the same CRT and block argument includes all copies of p in the multiplier, with no p-test on the input. It bounds the true \(L/X\) mass by the displayed probability times \(O(1/\phi(d))\). (One may instead group \(p^{v_p(s)}d\) as the large part in that estimate.) Summing over d gives the same negligible normalized cost as for the model.

For \(S_Z\le X^a\), apply (2) with \(g_s=1\) or the indicator of the required conditioning. By triangle inequality the left sides in (1) are bounded by \(O(p_0(c^2+e^{-a/c}))+O_{A,c}(L^{-A})\). Since \(p_0\gg1/L\), divide by it as appropriate, then take X to infinity for each fixed c and finally let c decrease. This proves (1) without allowing any input exponent margin to depend on X.

Finite checks of the model and polynomial inequalities: dyadic-record97.py. The dyadic gain is specific to actual prime moduli in this argument; no additional whole-wall saving is inferred.
