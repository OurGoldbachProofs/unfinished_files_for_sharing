# R87c · Beyond the square-root graph budget via six-step Gauss cycles

**Paper candidate, not a claim of priority.** Unlike [R87a §4](matching.md), this gives an analytic deletion. It concerns a specified family of *whole* product matchings of a complete numerator row. Unlike [R86 sparse graphs](../../round86/literature/gauss-graph.md), the number of matchings can be a power **above** \(\sqrt p\), at the price of a check on the three-sum energy of their labels. Unlike [R86 slants](../../round86/literature/slanted-order.md), these need not be translates of low-order characters. It is not a bound on the rest, a subtraction from a numerical budget, or a theorem about an arbitrary edge mask.

## 1. Local proposition

For an odd prime p, set \(m=p-1,\ \Gamma=\mathbb Z/m\). Write the multiplicative characters of \(\mathbb F_p^\times\) as \(\chi^i\) in any generator. For \(c\ne0\bmod p\) put
\[
 g(i)=p^{-1/2}\sum_{u\ne0}\chi^i(u)e_p(cu),\quad
 D_{ji}=(\sqrt p/m)g(i-j),\qquad K_{ji}=w(i+j)D_{ji}.
\]
The entries indexed by \(i+j=s\) form a product matching. Let \(|w|\le 1\) be supported on \(S\subset\Gamma,\ r=|S|\), and
\[
 E_k(S)=\#\{s,t\in S^k:\sum s_l=\sum t_l\ \text{in }\Gamma\}.
\]
In counting norm,
\[
 \boxed{\displaystyle
     \|K\|_{\rm op}^{6}\ \ll\ \frac{r^3}{p^2}+\frac{E_3(S)}{p^{5/2}}.}       \tag{1}
\]
The implied constant is absolute. Thus the same right side to the power \(1/6\), times \(\|a\|_2\|b\|_2\), bounds
\(\sum_{s\in S}|\sum_{i+j=s}D_{ji}a_i\bar b_j|\):
choose the argument of w *after* forming each matching. This includes adaptively selected S; the energy bound must hold for the actual selected set.

**Input.** We use the disjoint hypergeometric-sum bound of Katz (1990, Thm 8.4.2) as stated and used in [Ping Xi, *Equidistributions of Jacobi sums*, v1, pp.4–6, Lemma 2.2 and §3.1](https://arxiv.org/pdf/1809.04286v1#page=4), including its value bound at \(t=1\). Specifically, for disjoint exponent multisets A,B of the same size \(1\le k\le3\) and \(t\ne0\) it gives
\[
 \left|\sum_{\prod x_i=t\prod y_j}
 \chi^{A}(x)\overline{\chi^{B}(y)}
 e_p(c(\textstyle\sum x_i-\sum y_j))\right|
 \le k p^{(2k-1)/2} .                                                 \tag{2}
\]
All variables are units and the character products are componentwise. The c-change is a scaling of all x,y. Repetitions on one side are allowed. We use the numerical bound, not any claim that a stalk at 1 has full rank. Also \(|g|\le1\), with equality except at the principal character, by the usual Gauss identity (source and Lean normalization in R86). Neither (1) nor the matching deletion below is a theorem asserted by those sources.

For two *unequal* multisets A,B of length 3,
\[
 \left|\sum_{i\in\Gamma}
     \prod_{a\in A}\overline{g(2i+a)}\prod_{b\in B}g(2i+b)\right|
       \ll\sqrt p.                                                     \tag{3}
\]
Cancel common factors in pairs at a cost \(O(1)\): only finitely many i give a zero exponent. At least one factor remains on both sides. The sum over \(2i=x\) equals the sum over x weighted by \(1+\chi^x(-1)\), **not** a simple change of variable. Expanding the remaining \(2k\) Gauss sums and summing x imposes product ratios \(1,-1\) respectively. By (2) the bound is \(2m p^{-k} k p^{(2k-1)/2}+O(1)\).

**Our step: the six-cycle multiplicity.** Expand \({\rm tr}((K^*K)^3)\), with edge pairs
\((i_l,j_l),(i_{l+1},j_l)\), the former conjugated, \(i_4=i_1\). Put
\[
 s_l=i_l+j_l,\quad t_l=i_{l+1}+j_l,\quad
 d_l=\sum_{v<l}(t_v-s_v),\qquad A_l=2d_l-s_l,\quad B_l=A_l+t_l-s_l.
\]
The six labels run over exactly the solutions counted by \(E_3\); for each, \(i_1=i\) is free and determines the cycle. The Gauss exponents are \(2i+A_l,\ 2i+B_l\), while the six w-factors do not depend on i. Formula (3) applies except when \(B_l=A_{\pi(l)}\) for a permutation \(\pi\) of the three positions. In that case
\[
   s_l=2\sum_{v<l}(A_{\pi(v)}-A_v)-A_l.
\]
This is a linear system in A, not in general a triangular one. Its integer determinant for the six lexicographic permutations is \(-1,1,1,-1,-3,1\). Modulo m each s has at most the absolute determinant many preimages, by integer Smith form. Each preimage fixes t. Consequently at most \(8r^3\) label configurations are exceptional, or \(6r^3\) if \(3\nmid m\). Their inner sums cost at most m. Multiplication by \(p^3/m^6\) gives (1), since the sixth power of the operator norm is no larger than the trace. ∎

## 2. Range, arithmetic interpretation and limits

For \(0<\delta<1/2\), assume
\[
                         E_3(S)\le p^{5/2-\delta}.                    \tag{4}
\]
Since \(E_3\ge r^6/m\), we have \(r\le p^{7/12-\delta/6}\). The norm in (1) is \(O(p^{-\delta/6})\): indeed \(r^3/p^2\le p^{-1/4-\delta/2}\). A convenient sufficient criterion is
\(E_2(S)\le p^{5/2-\delta}/r^2\) for \(r>0\), by Young's inequality \(E_3\le r^2E_2\). In the opposite direction, for unit vectors, if the sum of the matching absolute values on \(r=p^{1/2+o(1)}\) labels is \(p^{-o(1)}\), then (1) forces \(E_3(S)\ge p^{5/2-o(1)}\), hence \(E_2(S)\ge r^{3-o(1)}\). This is only a necessary structure test. It concerns a set of labels of the stated size, not the entire row.

The power gain over the cardinality test is nonvacuous. For fixed \(0<\epsilon<1/12\) take \(r=\lfloor p^{7/12-\epsilon}\rfloor\). A random r-subset of \(\Gamma\) has
\(\mathbb E E_3\ll r^6/m+r^3\).
Indeed group the six positions by equality. With k distinct values and at least one nonzero net coefficient, a coefficient of size 1, 2 or 3 leaves at most three choices for its variable given the rest; the cost is \(O(m^{k-1}(r/m)^k)\). If all coefficients vanish, \(k\le3\). This proves existence under (4), e.g. with \(\delta=3\epsilon\), also when sampling inside any set of \(\gg p\) labels. We can require high order by removing all characters of order \(\le p^{1-\eta}\), any fixed \(\eta>0\), since these number at most \(p^{1-\eta}\tau(m)\). For any fixed bounded list of the R86 slants one can also start with the \(\gg p\) labels on which a positive proportion of edges survive: there are only \(o(p^2)\) forbidden pairs, by the gcd condition there. This makes no assertion of nonzero true weight on each pair. For a prime modulus an uncut union of r full matchings has both degrees r, so the absolute Schur test costs \(\asymp r/\sqrt p\), which no longer saves here.

At this size the estimate does **not** allow arbitrary phase choice separately on the edges, rescaling by \(m/r\), or adding \(m/r\) such bounds for a partition. For example, with unit, flat character coordinates one could align individual entries and obtain \((1+o(1))r/\sqrt p\), since each matching meets at most two principal Gauss entries. On all product labels \(E_3=m^5\); in fact D is unitary. Structured S can fail (4). No inference about the sign of the untested high-energy core follows.

## 3. Actual fixed shift: retaining the previous cuts on the same table

Take the complete rows of [R87a §§3–4](matching.md), \(L=\log X,\ \ell=\log L,\ h=\pm2,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S_2X/L^2\). On \(X<n\le2X\) the lists are \(LP\) and \(Lf'\), P the true prime indicator,
\(f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{(.46,\infty)}\);
\(F_I=1_{n=rs,\ r<s\text{ primes},\log_Xr\in I}\). The signed numerator term is
\[
       e(-h\beta)\sum_{\chi,\xi}D^{(q)}_{\xi\chi}a_\chi\bar b_\xi,
\]
with unitary coefficients of the two actual high vectors, including lifted corrections. The matrices and cuts are those of [R83](../../round83/lead/conductors.md), [R84b](../../round84/lead/quotients.md), R86 slants and finally the R86 adaptive graph. The odd quotient projection is used only if paid separately, e.g. for the mean of orientations. The following estimate itself is valid in each orientation.

At each odd \(p\parallel q,\ p>\exp(\ell^2)\), let \(S_p\) be **any** set satisfying (4) in the p-local character group, chosen measurably for each \(q,\beta\), possibly from the true vectors. Delete the union of edges such that, for at least one eligible p, the product of the two local characters lies in \(S_p\). Then the absolute cost *after the complete numerator sum*, integrated and summed over q, is \(o(X)\), hence \(o(H)\) in the unweighted count. Without the optional R86 adaptive graph, it is \(O_A(XL^{-A})\) for every A. In that case one can even arrange the union by a first eligible p and take absolute values after each **local product matching** within that first-p block. With the graph one uses its own smaller rate. The choices are subject to the energy requirement on every actual row, not to a prediction about typical prime coefficients.

**Proof.** First consider one fixed p-local matrix in the CRT product, with \(c=-h(q/p)^{-1}\bmod p\). Formula (1) permits arbitrary matching weights on \(S_p\). The earlier low-order cuts cost \(p^{o(1)}\) on this small norm: each order-divisibility indicator is an average of separated phases and hence a contraction on any matrix norm of this kind; Möbius inversion and a bounded number of slants cost at most a fixed power of \(1+\tau(p-1)\). Thus the norm on the selected part is \(O(p^{-\delta/7})\) for p large. On the old good-order part the norm is at most \(1+O(p^{-c_0})\) by the independent R86 slant result, with fixed positive \(c_0\). The good part also excluding \(S_p\) has norm at most \(1+O(p^{-c_1})\) with \(c_1>0\), by subtraction. The cuts on a single leg are projections on the entire vector.

Order the eligible primes and partition by the first hit. Expand the two R83 joint cuts in divisors s,t as there. At a prime \(l\mid[s,t]\) the local matrix is on the diagonal or on its principal entry, so even with all the new local masks it has norm \(\le1/(l-1)\); the total divisor coefficient allowance for nonempty membership is 8. At the distinguished p this still gives a saving, including when p divides \([s,t]\). All other odd primes of exponent 1 are uncut unitary factors or have the old or further restricted good norm when unconstrained by s,t. The earlier prime powers cost at most 1 when unconstrained. A parity condition can be applied by the half-sum or half-difference of the two additive signs. Consequently the row operator norm is at most
\[
 \left(\prod_{l\parallel q,\ l>2}(1+8/(l-1))\right)
 \left(\prod_{p\ {\rm eligible}}(1+O(p^{-c_1}))\right)
 \sum_{p\ {\rm eligible}} O(p^{-\delta/7}+8/(p-1))
 \ll \ell^{O(1)} L e^{-c_2\ell^2}
\]
for some \(c_2>0\), by splitting the first product at L and using Mertens. This does not multiply a local p-saving by a general \(q^{o(1)}\). The estimate applies to arbitrary vectors since the operators are tensors before the summation and the row coefficients need not be. Changing the sign independently at each matching in its distinguished block is allowed, proving the absolute-value assertion.

If the previous adaptive graph of [R86 §2](../../round86/literature/gauss-graph.md) has already been removed, subtract just its intersection with this union, with these same phases. This remains a subset of the graph with entry multipliers of modulus at most one, costing \(O(L^{-1-\eta/2})\) in norm under its budget with parameter \(\eta>0\). Finally the true two energies are each \(O(XL)\) by R83 (3) and R84b Plancherel. This proves the claimed scales. No estimate is made for the incomplete arc complement. ∎

## 4. Reproducible genuine substitution

Run *py -3 -B round87/lead/cycle87.py* from the report root. The script imports the audited [R87a bias87.py](bias87.py) to use exactly the same true lists, \(X=2^{21}, p=257,\beta=0\), omitting the two L factors. Take generator 3 and both nonprincipal axes, retain the three high-order cuts \(i-j,i+j,2i-3j\not\equiv0\bmod4\), then remove the same 64-edge graph. Now take the symmetric labels
\[
       S=\pm\{58,66,74,78,94,98,106,114,126\}\pmod{256}.
\]
All have order 128. There are 18 labels, exceeding \(\sqrt{257}\), \(E_2=2174,\ E_3=564636<257^{2.4}\), of which 27408 label sextuples are fully paired. After the previous tests precisely 1116 entries are selected. The two orientations agree on this selection since the quotient is even. The real signed sum at this single row is approximately \(31766.98776734\) in either direction, nonzero **exactly**: in the power basis of \(\zeta_{256}\) its constant coefficient after multiplication by 131072 is \(-2269885680\).

For verification, a single entry uses two additive transforms and a numerator Gauss sum. Raising the additive root to any unit power reindexes the three sums with cancelling factors. Raising the multiplicative root to an odd power u relabels both indices by u, preserving the earlier cuts. Thus all Galois conjugates are recovered by moving S to \(uS\). Inverting the 128 odd conjugates gives the power basis coefficients of the integral multiple over \(\mathbb Z\); the absolute bound from *bias87.py* is also an upper bound on each coefficient by averaging. The script reconstructs inside that bound in the certified prime field and checks every image. It does not use a floating-point near-zero test. This example validates the bookkeeping; (1) need not give a numerically small bound at p=257. The finite cut parameters are not asymptotic size conditions. No portion of the unknown normalized signed scalar, or of the sufficient threshold .71512, is inferred from this one value.
