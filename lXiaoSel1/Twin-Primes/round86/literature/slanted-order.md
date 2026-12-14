# R86 · A slanted local-order deletion for the true prime pair residual

**Judgment: directly usable for a specified subblock, subject to independent paper review; not a bound on the retained scalar.** This is a deduction here, not a statement taken from the cited authors. Relative to [R84b §3](../../round84/lead/quotients.md), the new test discards pairs even when their quotient has full conductor **and** high order. The gain is an \(o(H)\) replacement of a nonempty family; its sign or numerical share before deleting it is not controlled. No numerical debit on the .71457 gate is taken.

## 1. Statement in the actual normalization

Take \(h=\pm2,\ L=\log X,\ \ell=\log L,\ N=\sqrt X,\ H=\mathfrak S_2X/L^2\), \(\mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\).
Use the dyad \((X,2X]\), \(P=1_{\mathbb P}\) and
\(f'=-P+\frac12 F_{(.161,.170]}+\frac12 F_{(.206,.46]}+F_{(.46,\infty)}\),
where \(F_I\) indicates a product of unequal primes with the smaller one's base-X exponent in I. On exactly the complete numerator rows of [R82b](../../round82/lead/signed-arcs.md), [R83](../../round83/lead/conductors.md) and the additional \(N/8<p\le N/4,\ |\beta|\le1/X\) prime rows of R84b, use their character components A and C of the transforms of LP and \(Lf'\). They are indexed by \(\chi,\xi\) respectively on the units modulo q, including any lifted nonunit corrections. The complete row pairs \(A\overline C\) against \(e(-hu/q)\), with a scalar \(e(-h\beta)\); \(e(x)=e^{2\pi i x}\).

Fix \(0<\delta<1\) and an absolute positive integer J. At each odd \(p\parallel q\) with \(p>\exp(\ell^2)\), prescribe at most J triples \((a,b,\psi)\), where a,b are integers with
\[
  \max\{(a,p-1),(b,p-1)\}\le p^{\delta/4},
  \qquad \psi\in\widehat{\mathbb F_p^\times}.
\]
Here \((\cdot,\cdot)\) denotes nonnegative gcd, not a ratio of exponents. The triples may vary by row, even by the continuous frequency if measurable, but **not** by the individual \(\chi,\xi\) or numerator u. Delete the union of pairs satisfying, at one such prime and one such triple,
\[
    \operatorname{ord}(\chi_p^a\bar\xi_p^{\,b}\bar\psi)
                         \le p^{1-\delta}.                         \tag{1}
\]
One may first impose the R82–84 high-conductor, common-principal, quotient-conductor, old relative-order and parity restrictions. In particular \((a,b,\psi)=(1,-1,1)\) tests the **product**, not the quotient. Restricted to the stated rows, the absolute value sum **after** complete numerator summation, summed in q and integrated in \(\beta\), is
\[
                 \ll XL\,\ell^{O(1)} L e^{-c\ell^2}
                    =o(X/L^A) \quad\text{for every fixed }A,
                                                                    \tag{2}
\]
with \(c>0\) depending on the fixed cut parameters. Dividing the log-weighted estimate by \(L^2\) gives \(o(H)\); dividing by \(\mathfrak S_2X\) gives \(o(1)\) in \(R=[f',P]_h-m_{f'}+o(1)\). The directions may be treated separately. There is no assertion for an incomplete set of numerators, and no assertion that the complementary rows contribute little.

## 2. Proof: noninvertible powers and the genuine slanted operator

Use the counting \(\ell^2\) norm on \(U=\mathbb F_p^\times\); local characters divided by \(\sqrt{p-1}\) are orthonormal. The CRT local additive frequency \(j=-h\,\overline{q/p}\pmod p\) is nonzero. Write \(T_zF(v)=F(vz)\), \(M_cF(v)=e(jvc/p)F(v)\); these maps are unitary. For \(d\mid p-1\) put \(G=U^d,\ g=|G|=(p-1)/d\). To select the subcondition that the order in (1) divides d, average
\(\bar\psi(z) A(u z^a)\overline{C(u z^b)}\) over \(z\in G\), before summing in u. This follows by orthogonality on G, since precisely characters of order dividing d are trivial there. With \(v=uz^b\), the operator from A to the C pairing becomes
\[
    K=\mathbb E_{z\in G}\bar\psi(z) M_{z^{-b}}T_{z^{a-b}}.
\]
If \(d\le p^{1-\delta}\), then \(g\ge\frac12p^\delta\). Put the second variable \(z'=zw\) in \(K^*K\); this is bijective on \(G^2\). Since \(T_y M_c=M_{yc}T_y\),
\[
 K^*K=\mathbb E_{w\in G}\bar\psi(w)
       \left(\mathbb E_{z\in G} M_{z^{-a}(w^{-b}-1)}\right)T_{w^{a-b}}.      \tag{3}
\]
The exceptional w with \(w^b=1\) have mass \((b,g)/g\le 2p^{-3\delta/4}\). As z varies, \(z^{-a}\) is exactly \((a,g)\)-to-one onto a subgroup of order \(g/(a,g)\ge p^{\delta/2}\) for all sufficiently large p. No division by a or b modulo \(p-1\) was used. For nonexceptional w the inner diagonal operator at every unit v has norm at most \(p^{-\gamma}\) by [Bourgain–Konyagin, Théorème/Theorem 2.1, p. 78, eq. (4)](https://www.numdam.org/item/10.1016/S1631-073X%2803%2900281-4.pdf#page=4), with a fixed \(\gamma=\gamma(\delta/2)>0\). Only that prime-field subgroup result is needed, not a corresponding estimate for arbitrary subsets. Thus
\[
   \|K\|\le (2p^{-3\delta/4}+p^{-\gamma})^{1/2}.                    \tag{4}
\]
For \(a=b\) this recovers a weaker variant of the old relative-order proof. For \(a=0\) or \(b=0\) the gcd condition fails, as it should: cutting one axis alone need not save anything in operator norm.

A second order-divisibility mask acts on **any** operator matrix by an average of unitary left/right translates and scalars of modulus one, so cannot increase its norm. Passing to exact orders by Möbius inversion and then a union of orders \(\le p^{1-\delta}\) costs at most \(\tau(p-1)^2=p^{o(1)}\) per triple. A fixed-size inclusion–exclusion over the triples (also intersecting the complements of the old fixed-exponent R84 order cuts if desired) therefore costs only \(p^{o(1)}\). The operator of the new local union, with any such old restrictions, has norm \(\le p^{-c}\) after decreasing c. The norm of the local old good-order mask alone is \(\le1+p^{-c}\) by the same argument and the norm 1 of the uncut multiplier.

## 3. Simultaneous masks at all primes

The individual high-conductor restrictions of R82 are projections on the two vectors, not entrywise losses. For the R83 two restrictions in m and k, work on the pairs where the complete multiplier does not vanish. There \(m=\iota(q)m_0,\ k=\kappa(q)k_0\) as proved in [R83 §2](../../round83/lead/conductors.md); entrywise masking does not resurrect zero entries. Expand their two good indicators as sums over \(s\mid m_0,\ t\mid k_0\) with coefficients bounded by \(2^{\omega(s)+\omega(t)}\). At \(p\mid[s,t]\) the local matrix is diagonal (or its single principal entry), with absolute value at most \(1/(p-1)\) because \(j\ne0\). Intersecting additional zero-one masks there does not alter this bound. This handles the case in which a slanted condition meets equality of two local characters; they are not assumed disjoint.

For rigor in taking the union over primes, expand the indicator of at least one new local event over nonempty subsets of eligible primes. Each term is a tensor product of local matrices. At a selected p use \(p^{-c}\) if unconstrained by s,t and \(1/(p-1)\) otherwise. At unselected p allow \(1+p^{-c}\) for the old good restriction only at eligible p, and norm 1 elsewhere unless constrained by s,t. The old order cut here uses the same eligibility threshold as R84. At each p the three nonempty choices of s,t membership have total coefficient allowance \(2+2+4=8\). Decreasing \(c<1\), the total norm is at most
\[
 \prod_{p\parallel q,\ p>2}\!\left(1+\frac8{p-1}\right)
 \prod_{p\ {\rm eligible}}(1+p^{-c})
 \left\{\prod_{p\ {\rm eligible}}(1+17p^{-c})-1\right\}.
\]
Other prime powers contribute norm at most 1. The first product is \(\ll\ell^{O(1)}\) by splitting at L and using Mertens below L. Since \(q\le\sqrt X\), the last two factors are \(O(1)\) and \(O(L e^{-c\ell^2})\), respectively. A parity split is a half-sum or half-difference of the two choices of nonzero j (simultaneously reversing the global sign). CRT tensor norms give this estimate for arbitrary vectors, without assuming their coefficients factor. Finally Cauchy in q and \(\beta\) with the two R83 §3 (3) energies at 1 and Plancherel on the disjoint extra R84 prime rows gives (2).

## 4. A nonempty high-order example at the actual weights

Run only the local standard-library [slanted_row.py](slanted_row.py): X=\(2^{21}\), p=257 in \(N/8<p\le N/4\), \(\beta=0\). Project both actual lists off their unit means and set the zero residue to zero. Call the resulting count vectors A,C here (without the L weights). For the order-dividing-d mask with trivial \(\psi\), additionally cutting relative order to divide r, additive orthogonality gives exactly
\[
 p\,\mathbb E_{z\in U^d,\,w\in U^r}
         \sum_{x\in U} A_x C_{x z^{a-b}-h z^{-b}/w}.
\]
Taking the difference \(r=256\) minus \(r=64\) keeps precisely relative order \(>p^{3/4}\), since \(p-1=256\). The four true counts are 140336, 15177, 146718, 28523. With \((a,b,d)=(1,-1,64)\), both signs give the nonzero row \(-275761/16\), identical for \((2,-2,32)\) (noninvertible powers). With \((2,3,64)\) the two rows are \(-1194419065/1024,\ 1040304903/1024\), respectively. With \((1,1,64)\) both are zero as required. These are **finite local** diagnostics, not examples satisfying the asymptotic lower cutoff \(p>\exp(\ell^2)\) or a bound for the integral. Infinitely many growing prime rows have such previously untreated index pairs algebraically: take a full-order \(\chi\), \(\xi=\bar\chi\), giving relative order \((p-1)/2\) and product order 1. No nonvanishing claim on their prime coefficients is needed.

The remaining bottleneck is a signed estimate on the unrestricted high–high core and complement. Nothing in (2) implies \(\liminf R\le .71457\), nor is there a subtraction from W.
