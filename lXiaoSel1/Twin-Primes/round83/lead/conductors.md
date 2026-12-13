# R83 · A simultaneous product-conductor and common-principal sieve on the true high–high term

**Outcome.** On the actual fixed shift +2, some conductor pairs left by [R82b](../../round82/lead/signed-arcs.md) can be discarded even though **both** individual conductors exceed their R82 cuts. This is a signed complete-numerator estimate at the required scale. It gives neither a relative fraction of the discrepancy nor a new twin lower bound. Paper argument only; no Lean runs or change to R82. A separate [semiprime-null test](null.md) uses the same calculation but has its own benchmark.

## 1. Endpoint and source audit

Use \(L=\log X,\ \ell=\log L,\ N=\sqrt X,\ e(t)=\exp(2\pi it),\ H=\mathfrak S_2 X/L^2\), where \(\mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\). Write
\[
 [c,P]=H^{-1}\sum_{X<n\le2X} c(n)1_{\mathbb P}(n+2),\qquad B=[P,P].
\]
Here P on either side denotes the prime indicator. \(F_I\) indicates \(n=rs\) with \(r<s\) genuine primes and \(\log_Xr\in I\). Put
\[
 f=-P+\tfrac12 F_{(.161,.46]}+F_{(.46,\infty)},\qquad
 J=(.170,.206],\qquad f'=f-\tfrac12 F_J .
\]
Then \(D_X=[f,P]+o(1)\) for the actual [R81 (1)](../../round81/lead/bridge.md) test. No change of orientation is made. I rechecked [R82c](../../round82/lead/band.md) and reran its integer and rational certificate: \(\limsup\mathcal R_{F_J}/2<.264325221\) on the project inputs. The coefficient in \(D_X\) is \(+1/2\), not 1. The major term of f, not of \(f'\), enters
\[
 D_X=-1+\tfrac12\log(839/161)+\tfrac12\log(54/46)
                 +\mathcal R_{F_J}/2+\mathcal R_{f'}+o(1).
\]
Consequently \(\liminf\mathcal R_{f'}\le .333424\) would give \(\liminf D_X<.503323717\) and \(\limsup B>.0000104\), since \(\liminf(D_X+1.5B)>.5033394\). This is still **unproved**. The result below trims \(\mathcal R_{f'}\) without changing that threshold.

Pinned source review: CGandGameEngineLearner/goldbach-proofs, b7915e0f7172b5a939700f953cc5a8b577d6841e. Both entries were read in the local git objects, not inferred from the short titles.

* [#879, Conjectures.Goldbach.FareyHyperbolaRectangles, 6157–6167](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/FareyHyperbolaRectangles.lean#L6157-L6167), blob 4c313994efc7c8537a67dc5eaed33bce59a05c4f, uses spectral_error and rectangle_two_errors. It counts \(ij=c\bmod q\) in two *integer* intervals of residues for unit c with discrepancy \(O_\epsilon(q^{1/2+\epsilon})\) about \(|I||J|\phi(q)/q^2\). The axis \(rs=n\) would use \(c=-2\) if testing \(q\mid n+2\); this excludes even q, and testing one divisor is not the Fourier product in §2. Even for odd q the interval result is not a statement about selected prime coordinates. For example at an odd prime modulus, for a quadratic character \(\chi\), the signed sum with weights \(\chi(i),\chi(j)\) over the full nonzero intervals is exactly \((q-1)\chi(c)\), although the two separate means vanish. Thus the corresponding uniform bounded-weight replacement is false. Equivalently, restricting both coordinates to quadratic residues when c is a square doubles the independent prediction. The R82 top family even has \(4\mid q\). An integer-axis cancellation cannot be entered as a saving on the pair of prime transforms.
* [#852, SharpMultiplicativeInterval.sharp, 36–81 and Conjectures.Goldbach.SharpMultiplicativeLargeSieve, 85–87](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/SharpMultiplicativeLargeSieve.lean#L36-L87), blob c2b3cf620e6c65a93920d5ee4433a4ae9ec5cf6c, uses separated_additive_sieve and primitive_character_energy_le. It accepts arbitrary fixed complex coefficients on consecutive integers of length H' with constant \(H'+D^2\) in the sum of squared character transforms over primitive conductors \(\le D\), weighted by \(d/\phi(d)\). It therefore accepts the true prime or semiprime lists, unlike #879. Alone it supplies no signed gain. [The interval calculation](interval.md) gives a first high–high deletion with this input. Here an exact rescaling of the arcs improves it further; this improvement does not require treating a nonprimitive character as primitive.

## 2. Exactly which products can be removed?

Use the disjoint R82b arcs \(\mathfrak A\cup\mathfrak E\) with reduced numerator u, denominator \(q\le N\) and half-width \(b_q\); throughout \(b_q\le4/(qN)\). On those arcs retain the R82 high terms: in the primitive extension G, conductor \(>X^{.31}\); for the genuine nonunit correction U, \(>X^{.24}\). Write the two numerator transforms as
\[
 A(u)=\sum_{\chi\bmod q}a_\chi\chi(u),\qquad
 C(u)=\sum_{\xi\bmod q}c_\xi\xi(u),
\]
for the P and the \(f'\) side respectively, at each fixed \(q,\beta\), \(|\beta|\le b_q\). These character coefficients include the factor L from the original transforms. All characters on smaller moduli in U are lifted to q on the unit group. Define
\[
 d=\operatorname{cond}\chi,\quad d'=\operatorname{cond}\xi,\quad
 w=\operatorname{cond}(\chi\bar\xi),\quad
 m=q/[d,d'],\quad k=q/w.
\]
Here the square brackets between integers denote lcm. **In addition to the R82 exclusions**, drop every pair satisfying either
\[
       m\ge T,\qquad k\ge K,\qquad
       T=L\ell,\quad K=\exp(2\ell^2/\log\ell).                    \tag{1}
\]
The change is \(o(X)\) in the log-weighted integral, hence \(o(1)\) in the normalized residual, or \(o(H)\) in the original unweighted sum. In fact the bound is valid with absolute values after the complete numerator sum for each \(q,\beta\), before integration and summation in q. The two regions in (1) overlap: the proof treats their **union**, not the sum of two potential savings. One can also take \(T=L\omega(X)\) with any prescribed \(\omega\to\infty\), and \(K=\exp(c\ell^2/\log\ell)\) with fixed \(c>1\). They do not constrain the full remaining complement arc \(\mathfrak C\).

Define two odd squarefree products
\[
 m_0=\prod_{\substack{p\parallel q,\ p>2\\\chi_p=\xi_p=1}}p,
 \qquad
 k_0=\prod_{\substack{p\parallel q,\ p>2\\\chi_p=\xi_p}}p.
\]
The local subscripts mean restrictions to the CRT factors. A coefficient pair is summed against \(e(-2u/q)\) over all units. At an odd prime power \(p^j\parallel q,\ j\ge2\), if \(\chi_p\bar\xi_p\) factors through \(p^{j-1}\), summation over the lifts gives zero. At \(2^j\parallel q,\ j\ge3\), if the product factors through \(2^{j-2}\), the same lift test gives zero; if primitive at \(2^j\), the two lifts of any unit modulo \(2^{j-1}\) also cancel. At \(j=2\) only the principal product survives, and \(j=1\) is automatic. In fact in R82 the prime G side, when its coefficient is nonzero, has \(q/d\) squarefree and coprime to d (the Gauss sum at frequency 1). Hence for every contributing pair
\[
                  k=\kappa(q)k_0,\qquad m=\iota(q)m_0,
\]
where \(\kappa(q)\) equals \(1,2,4,2\) for \(v_2(q)=0,1,2,\ge3\), respectively, and \(\iota(q)=2\) only if \(v_2(q)=1\), otherwise 1. Thus the tests (1) can be made on \(m_0,k_0\) with thresholds \(T/\iota(q),K/\kappa(q)\) respectively. Noncontributing pairs may be put into or left out of these tests since they vanish individually after complete numerator summation.

## 3. Local orthogonality and integrated energies

Use the ordinary counting norm \(\|A\|_q^2=\sum_{u\bmod q}^*|A(u)|^2\). For \(h\) an odd product of primes dividing q exactly once, \(A_h\) means the orthogonal projection retaining only characters principal at h. More generally let \(s,t\) be such products and \(h=[s,t]\). The complete numerator pairing restricted to \(s\mid m_0,\ t\mid k_0\) has absolute value at most
\[
                  \frac{\|A_s\|_q\|C_s\|_q}{\phi(h)}.               \tag{2}
\]
Indeed partition the two s-projections by their character on h. Only equal parts pair. The additive character on the h coordinate has unit frequency, including the CRT inverse, so its sum over units has absolute value 1 instead of \(\phi(h)\). Cauchy on the other coordinate and then on the orthogonal parts gives (2). A projection depending on q and \(\beta\) but not u is allowed. No assertion is made after absolute values on individual character pairs.

For either actual side we have
\[
 \mathcal E_h(A):=\sum_{\substack{q\text{ in these arcs}\\ h\mid q,\ (q/h,h)=1}}
   \int_{-b_q}^{b_q}\|A_h\|_q^2\,d\beta
            \ll \frac{XL}{\phi(h)},                                \tag{3}
\]
and likewise for C, with zero understood when h is not odd squarefree. Here is the sharpening over [the #852 estimate](interval.md). We may undo all conductor cuts for this energy bound by orthogonality, **separately** for G and U. True lists have squared coefficient mass \(O(XL)\) after the L weighting, by PNT and the bounded harmonic sum over the possible first prime.

First, on any disjoint collection of complete-numerator arcs with denominators v, the true transform itself has integrated energy \(O(XL)\) by Plancherel. For the correction (R82b (2)) at modulus v and a prime \(r\mid v\), apart from a bounded scalar it is
\[
       S_r(u/v+\beta)=L\sum_{X/r<s\le 2X/r,\ s\ {\rm prime}}
                                   e(rs(u/v+\beta)).
\]
At most three allowed r divide v. Integrate each separately and use disjointness for each r, even if retaining only moduli divisible by r. Since \(\int_{\mathbb T}|S_r|^2\ll XL/r\) and \(\sum_{X^{.161}<r\le N,\ r\ {\rm prime}}1/r\ll1\), the total correction also costs \(O(XL)\). Thus G alone costs \(O(XL)\). This proves (3) at \(h=1\).

Write \(q=hv\). First take G without cuts. Its principal projection at h is exactly \(\mu(h)/\phi(h)\) times G at modulus v and numerator \(\bar h u\bmod v\), by the Gauss sum factorization, since the coefficient list uses primitive values in both expressions. In the counting norm the new numerator has \(\phi(h)\) lifts, for a net cost \(1/\phi(h)\). The reduced arcs at v with half-width \(b_{hv}\) are disjoint: the numerator centers of two distinct reduced fractions are separated by at least \(1/(vv')\), while the sum of the half-widths is at most \(8/(h^2vv')\), since \(v,v'\le N/h\). This suffices for every odd \(h\ge3\). We can therefore use the preceding energy argument at v.

On U the terms with \(r\nmid h\) have the same factor and rescaling: average \(e(su/(q/r))\) over the h coordinate using \((s,h)=1\), and the bounded coefficient \(b(r,q)\) from R82b (2) is unchanged. For \(r\mid h\), average only over \(h/r\). Now the coefficient in U is \(r/(r-1)\); the factor is \(\mu(h/r)/\phi(h/r)\). Apart from these factors the resulting transform is the prime sum on \((X/r,2X/r]\) at reduced numerator \(\overline{h/r}\,u\bmod v\), with frequency displacement \(r\beta\). The arcs with half-width \(rb_{hv}\) are disjoint since \(8r/h^2<1\) for \(r\mid h,\ r>X^{.161}\). Thus each such r costs at most a constant times
\[
             \frac{\phi(h)}{\phi(h/r)^2}\ \frac1r\ \frac{XL}r
                     \ll XL/\phi(h).
\]
There are at most three such r. This proves (3), including the case when a prime factor on the selected list is part of the omitted conductor.

## 4. Signed union, not independent budgets

On squarefree arguments let \(\alpha_T(s)=\sum_{b\mid s,\ b\ge T}\mu(s/b)\). Then \(1_{m_0\ge T}=\sum_{s\mid m_0}\alpha_T(s)\). The actual threshold may vary from T to \(T/2\) by the factor at 2. Use (2) with \(t=1\), integrate and apply Cauchy and (3). The first removal costs at most
\[
 XL\sum_{s\ {\rm sf}}\frac{\sum_{b\mid s,\ b\ge T/2}1}{\phi(s)^2}
                 \ll XL/T=o(X).                                    \tag{4}
\]
Indeed \(s=ba,\ (a,b)=1\), and \(\sum_{b\ge x}1/\phi(b)^2\ll1/x\) by dyadic summation from \(\sum_{n\le y}(n/\phi(n))^2\ll y\). The latter follows by expanding the product with nonnegative prime coefficients \((p/(p-1))^2-1=O(1/p)\).

It remains to remove only the pairs satisfying \(m<T,\ k\ge K\). Expand \((1-1_{m\ge T})1_{k\ge K}\) by the two Möbius formulas. For each q, (2) with the norms enlarged to the full norms bounds the cost by \(\|A\|_q\|C\|_q\) times at most
\[
 \sum_{\substack{h\mid q,\ h\ {\rm odd\ sf}\\h\ge K/4}}
      \frac{8^{\omega(h)}}{\phi(h)}
   \le (K/4)^{-\nu}
      \prod_{p\mid q}\left(1+\frac{8p^\nu}{p-1}\right),\quad
    \nu=\frac{\log\ell-2\log\log\ell}{\ell}.                        \tag{5}
\]
For each p in \([s,t]\) the three choices give \(2+2+4=8\) using \(|\alpha(s)|\le2^{\omega(s)}\); at \(s=1\) the complementary coefficient is 1. For sufficiently large X, \(0<\nu<1\). Primes \(p\le L\) cost \(O(\ell/\log\ell)=o(\ell)\) in the logarithm, by the reciprocal prime bound. There are at most \(L/\ell\) larger ones and their total logarithmic cost is \(O(1/(\log\ell)^2)\). Thus (5) is \(L^{-2+o(1)}\) (or \(L^{-c+o(1)}\) in the variant). Use (3) at 1; the second removal also costs \(o(X)\).

**What survives.** Put the two tests \(m<T,\ k<K\) inside the *second* integral in R82b's \(\mathcal R_{f'}\), leaving the first untouched. Denote the result by \(\mathcal R^{\rm keep}_{f'}\). Then
\[
    \mathcal R_{f'}=\mathcal R^{\rm keep}_{f'}+o(1).
\]
The same holds on the individual lists, or any fixed subdivision. In particular one still needs, for this specific sufficient condition, \(\liminf\mathcal R^{\rm keep}_{f'}\le .333424\). Both characters can be primitive at the same large prime and have primitive quotient there: take \(q=4p\) with p an odd large prime, different nontrivial local characters at p and the unique nontrivial character at 4 on both legs. Then \(m=1,\ k=4\); their local sum need not vanish. No claim is made on their actual aggregate sign, or on the full complementary frequencies.
