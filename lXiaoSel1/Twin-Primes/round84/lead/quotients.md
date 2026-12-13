# R84b · Full-conductor quotients at a prime, and a local order cut

**Result in the R83 normalization.** This deletes a family on the full-conductor side, with both signs of the fixed gap and the true P and \(f'\) lists. It is not a claim that the principal term is all that remains, nor does a small numerical average on a thin family settle the signed inequality. [R84a](threshold.md) changes the *sufficient threshold*, independently of this deletion.

## 1. Complete sums that really occur near the top

Keep [R82b §§2–4](../../round82/lead/signed-arcs.md) and [R83 §§2–4](../../round83/lead/conductors.md), and use \(h=2\) or \(-2,\ L=\log X,\ \ell=\log L,\ N=\sqrt X,\ e(t)=\exp(2\pi i t)\). All transforms have coefficients \(L c(n)\) on \(X<n\le 2X\); \(P\) is prime and
\[
 f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{.46}
\]
uses true unequal two-prime products ordered by the smaller factor as in R84a. The integral is the real part against \(e(-h\alpha)\), divided by \(\mathfrak S_2 X\). Only this normalization corresponds to the count divided by \(H=\mathfrak S_2 X/L^2\).

Enlarge the R82b complete-sum region by taking **out of the previously untouched complement** all reduced fractions with
\[
               p\ \text{prime},\quad N/8<p\le N/4,\qquad |\beta|\le1/X.
\]
These are not in the old upper range, which required \(4\mid q\). For large X the centers are at least \(16/X\) apart. Against an old upper denominator q the distance is \(\ge4/(qN)\), whereas its half-width is \(\le4/(qN)-2/X\). Against the small and middle ranges the distance is \(\ge4L^C/X\). Denote the region left over after this extraction by \(\mathcal C_0\).

On a new prime row, projection off the constant on reduced numerators is **exactly** the nonprincipal part. For sufficiently large X all these characters have conductor \(p>X^{.31}\). Even if a list contains multiples of p, their additive phase at \(u/p\) is 1, so they contribute only to the constant. In R82b notation the correction has modulus 1. For a true list c in the display, write \(D_x=L\sum_{n\equiv x\bmod p}c(n)e(n\beta)\). Then
\[
 \sup_x |D_x|\ll X/p,\qquad
 S_c^{\rm const}=D_0-(p-1)^{-1}\sum_{x\ne0}D_x.
\]
For the bound, count \(x+pj\) on the dyad, sieving out all primes up to \(X^{.01}\). All list entries survive, including either orientation of the shifted count since the transform is on the unshifted list. Each such prime forbids one residue of j as \(p>X^{.01}\). The elementary dimension-one Selberg upper bound gives \(\ll X/(p L)\): e.g. take support \(R=X^{.01}\), reciprocal denominator \((\sum_{d\le R}\mu^2(d)/\phi(d))^{-1}\ll1/L\), and bound the floor error by \((\sum_{d\le R}d)^2=O(R^4)\). This argument does not impose any large-modulus PNT on individual factors.

Thus \(\sum^*_{u\bmod p} e(-hu/p) S_c(u/p+\beta)=pD_h-\sum_x D_x=O(X)\); likewise for the conjugate with the residue reversed. Terms with a constant leg in the complete product cost \(O(X^2/p)\), hence after integration and summing over these primes \(O(X/L)\). This uses the signed complete sum, not Cauchy on one constant leg. For all remaining pairs \(\chi,\xi\), \(d=d'=p\). If \(\chi=\xi\), the additive scalar is \(-1\) instead of \(p-1\); orthogonality and the integrated energies \(O(XL)\) put their total below \(O(XL/N)\). Thus exactly the **nontrivial quotient** case \({\rm cond}(\chi\bar\xi)=p\) needs further work on these rows. The same proof applies to the triple list of [R83 null](../../round83/lead/null.md).

## 2. Odd relative character, not two odd factors

For \(U_q=(\mathbb Z/q)^\times\) write \(T(F,\chi)=\sum_{u\in U_q}F(u)\chi(u)\). I read [#965, OddCharacterMixedMoment, lines 5–52](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/OddCharacterMixedMoment.lean#L5-L52) in the pinned git object, without running Lean. It uses unit orthogonality and gives
\[
 \frac1{\phi(q)}\sum_{\rho(-1)=-1}\overline{T(F,\rho)}T(G,\rho)
      =\tfrac12\sum_{u\in U_q}\overline{F(u)}(G(u)-G(-u)).
\]
Use \(F(u)=e(hu/q)\). Put \(A=\sum a_\chi\chi,\ C=\sum c_\xi\xi\) for the two retained transforms, and \(G=\sum a_\chi\bar c_\xi\chi\bar\xi\), with the sum taken only over currently admitted **pairs**. Then the theorem selects exactly \(\rho=\chi\bar\xi\) odd (conjugation does not change parity). This is the difference of the two complete numerator sums with opposite signs, divided by two. Neither a bound for one direction nor vanishing for a mixed product follows from the theorem alone.

For the orientation average use \(\cos(4\pi(u/q+\beta))\). Its odd part in u has the further factor \(-\sin(4\pi\beta)\). One may replace \(e(-h\beta)\) by 1 to \(o(X)\) on the complete rows in this note: the cost is \(O(L^{12}/X)\) times \(O(XL)\) times at most a fixed power of \(\ell\) by §3 below. Hence all odd relative characters drop in the **averaged** test. In the directed \(P,P\) term they also drop: the pairing at \((-u,-\beta)\) equals that at \((u,\beta)\) since the underlying prime list is real and cuts are conjugation-invariant and symmetric under exchange of factors. To see this even with pair cuts, conjugation sends each coefficient to the one with conjugated index at \(-u,-\beta\); swapping the indices makes the product real. The same reasoning does not annihilate the directed \(P,F\) odd part. Neither assertion treats the values at one numerator as negligible.

## 3. An order cut even when the conductor is maximal

Fix \(0<\delta<1\). On the old and new complete rows, after R83, one may **also delete** the union of pairs having, at any odd \(p\parallel q\) with \(p>\exp(\ell^2)\),
\[
                2\le {\rm ord}(\chi_p\bar\xi_p)\le p^{1-\delta}. \tag{1}
\]
This is a signed \(o(X)\) estimate on the original scale for **each** direction. It holds also when intersected with the parity cut. Order 1 there was already lost to \(k=q/{\rm cond}(\chi\bar\xi)\ge K_{\rm cut}\), since \(K_{\rm cut}=\exp(2\ell^2/\log\ell)\). On a new prime denominator (1) concerns primitive relative characters, not imprimitive ones.

Here is the additional input: [Bourgain–Konyagin, C. R. Acad. Sci. Paris 337 (2003), Theorem 2.1, p. 78](https://www.numdam.org/item/10.1016/S1631-073X%2803%2900281-4.pdf#page=4) gives a power saving over any multiplicative subgroup \(H_0\subset\mathbb F_p^\times\) of size \(\ge p^{\delta/2}\):
\[
 \max_{j\not\equiv0\bmod p}
   \left|\frac1{|H_0|}\sum_{z\in H_0}e(jz/p)\right|\le p^{-\gamma}
\]
with \(\gamma>0\) depending only on \(\delta\), for p sufficiently large. We make no effective numerical claim for \(\gamma\).

Use the counting norm on \(U_q\) so that the character table divided by \(\sqrt{\phi(q)}\) is unitary. In the CRT coordinate p the additive frequency is \(j=-h\,\overline{q/p}\not\equiv0\bmod p\). To restrict the **relative** order to divisors of \(d\mid p-1\), replace the local multiplier \(e(ju_p/p)\) by
\[
  |H_0|^{-1}\sum_{z\in H_0}e(j u_p z/p),\qquad H_0=(\mathbb F_p^\times)^d .
\]
Indeed changing the numerator variable by z projects the product character onto those trivial on \(H_0\). Its size is \((p-1)/d\), so for \(d\le p^{1-\delta}\) the operator norm is at most \(p^{-\gamma}\). Use Möbius inversion for exact order, then sum in d. The total local norm for (1) is \(\le\tau(p-1)^2p^{-\gamma}\le p^{-\gamma/2}\) eventually. Importantly this estimates a sum over **all pairs** in the local block, not their absolute values one pair at a time.

The old m and k cuts do not undo the saving. As in [R83 §§2–4](../../round83/lead/conductors.md), one can replace m and k by \(\iota m_0,\kappa k_0\) on the nonzero pairs. Expand the two good indicators by Möbius as sums over \(s\mid m_0,\ t\mid k_0\), with coefficients bounded by \(2^{\omega(s)+\omega(t)}\). The constrained coordinates in \([s,t]\) each require equality of the two local characters; for s they are both principal. They have local norm \(\le1/(p-1)\) by R83 (2). Where (1) also occurs the intersection is empty. At all other coordinates the norms multiply by CRT; this holds for arbitrary coefficient arrays by the tensor product of the local matrices. The individual conductor cuts can be imposed on the vectors before this calculation. R83's replacements are legitimate with extra pair masks because every discarded Gauss scalar is zero separately.

Thus the norm of the union inside both good indicators is at most
\[
 \prod_{\substack{p\parallel q\\p>2}}\left(1+\frac8{p-1}\right)
 \left\{\prod_{\substack{p\parallel q\\p>\exp(\ell^2)}}(1+p^{-\gamma/2})-1\right\}.
\]
Here the second factor uses inclusion–exclusion on a nonempty set of selected coordinates. The first is \(\ll\ell^{O(1)}\): split at L and bound the larger factors by their number times \(1/(L-1)\) in the logarithm. The second is \(O(L e^{-\gamma\ell^2/2})\). For the parity projection take a half-sum or half-difference using the frequency \(-h\) as well. Without the order cut only the first factor is needed. Cauchy over q and \(\beta\) with the two R83 (3) energies at 1, and Plancherel on the extra disjoint rows, gives the claimed error. This proof includes surviving nonunit pieces at old q, because it uses the actual lifted characters of R82b, not a presumption that both integer arguments are units.

## 4. Data and remaining signed estimate

The [replay](prime_rows.py) uses X=\(2^{21}\), all 30 prime denominators in the new interval, and genuine dyad counts \(140336,15177,146718,28523\) on P, the low, middle and balanced F lists respectively. On each prime row it first computes **exact** rationals at \(\beta=0\) (factor \(L^2\) omitted). Center the nonzero residue counts of each list by their mean on units and zero out residue 0. Denote those vectors by a and c. For a subgroup multiplier at z the numerator sum on the two nonprincipal projections is exactly \(p\sum_x a_{x+2z} c_x\) by additive orthogonality. The [CSV](prime_rows.csv) inverts subgroup averages, using \(d^4\le p^3\) for the small-order diagnostic. Example: at 191 the odd part on the P leg against P is zero and against \(f'\) it is \(-55568967/380\). The even, nontrivial, high-order part against \(f'\) equals \(360227146/361\) there but \(-114248519/179\) at 359. A pointwise sign is not in evidence.

For scale only, integrating \(-1\le X\beta\le1\) numerically and including \(L^2/(\mathfrak S_2 X)\) and \(d\beta\), the directed real parts summed over the 30 p are:

| other list | full | both nonprincipal | quotient trivial | quotient odd | order \(>p^{3/4}\) and even |
|---|---:|---:|---:|---:|---:|
| P | −.000029386 | .000124598 | −.000106098 | \(2.01\cdot10^{-10}\) | .000143942 |
| low | −.000056018 | .000091559 | .000004891 | .000059378 | −.000013647 |
| middle | .000465180 | −.000200807 | .000097878 | −.000015753 | −.000241347 |
| balanced | −.000210383 | −.000096049 | .000024151 | −.000081301 | .000033242 |
| \(f'\) | .000023584 | −.000275271 | .000181634 | −.000059488 | −.000238197 |

The quotient columns need not partition the total. This table retains the \(\beta\) phase; the P odd contribution is correspondingly tiny, not identically zero. Residue moments through degree 34 after centering at \(3X/2\) approximate that oscillation; 16- vs 24-node Gauss–Legendre differences summed in the maximum norm were below \(8\cdot10^{-15}\). This is **not** an interval proof, nor is this X in the asymptotic regime for the literal log cutoffs. The prime-row test uses nonprincipal projections and the indicated order cutoff directly, without claiming that these finite rows pass the moving R83 cuts. Run *py -3 -B round84/lead/prime_rows.py* from the report root; add *--csv* to regenerate the table.

The concrete sufficient inequality left over is
\[
 \liminf_X\frac{\Re}{\mathfrak S_2 X}\left\{
 \int_{\mathcal C_0}\!\cos(4\pi\alpha)S_P\overline{S_{f'}}\,d\alpha+
 \sum_{q}\int_{-b_q}^{b_q}\sum_{u\in U_q}\cos(4\pi u/q)\,
                       G_{q,\beta}^{\rm rem}(u)\,d\beta\right\}\le .71307 .
\]
Here the sum is over the old middle and upper rows and the new primes. The old pairs retain the R82 individual and R83 joint good cuts. The new pairs have both characters nonprincipal and unequal. In both cases retain only even quotient and fail (1) at every tested p. This expression is the orientation average of the **same two original residuals** to \(o(1)\). By [R84a](threshold.md) the inequality would suffice. No bound of this strength is proved.

A uniform operator shortcut cannot supply it. At a new prime p take unit vectors proportional to \(1_{\{\pm u_0\}}-2/(p-1)\) on both numerator sides. These are even with zero mean. Their cosine pairing is \(\cos(4\pi u_0/p)+O(1/p)\); trivial quotient costs \(O(1/p)\) and (1) costs \(o(1)\). Taking \(u_0=1\) or nearest \(p/4\) leaves limits +1 or −1. This refutes a uniform norm gain on all the surviving products for arbitrary such vectors. It is not a counterexample for the true prime transforms.
