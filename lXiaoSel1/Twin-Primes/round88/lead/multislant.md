# R88b · Concurrent affine bands, one operator completion, all eligible CRT factors

**Research note; paper result conditional only on cited mathematical inputs, not a priority claim.** Unlike [R88a](completion.md), the extra edges can be fixed **before** any vectors and independently of the nonzero additive frequency. Unlike [the batch29 prime-table theorem](../../community/batch29/universal.md), our prescribed set can be a growing union of nonparallel families at the same prime, and the conclusion on the original complete rows works simultaneously at all eligible primes. A row can have no eligible prime. We still estimate a superset with additional edges, not just the specified subtotal. We do not claim a bound for the remaining dense table.

## 1. A prime-table statement

Use \(p\) odd prime, \(m=p-1,\ \Gamma=\mathbb Z/m\), a generating character \(\chi\), and
\[
             D(c)_{ji}=m^{-1}\sum_{v\in\mathbf F_p^\times}
                       e_p(cv)\chi^{i-j}(v),\qquad c\ne0.
\]
Set \(D=D(1)\) and \(D[E]=1_E\odot D\), where \(\odot\) means entrywise product. For a linear form \(A i+B j\) put \(g(a)=\gcd(a,m)\). Fix \(\kappa>0\) so small that
\[
             10^5\kappa<\min(1/10,\epsilon_*,\sigma_*).
\]
Here \(\epsilon_*,\sigma_*\) are valid exponents in the two-axis bound of [R87d §2](../../round87/lead/affine.md) with Fourier maximum at most \(p^{-1/4}\). These are existence constants, not a practical numerical range. On the p-table take at most \(p^\kappa\) lists
\[
 T_\nu=\{(j,i):A_\nu i+B_\nu j\in S_\nu\},\qquad |S_\nu|\le p^{1/2+\kappa},
 \quad \max\{g(A_\nu),g(B_\nu),g(A_\nu+B_\nu)\}\le p^\kappa.             \tag{1}
\]
Translations are absorbed in the labels \(S_\nu\). Assume
\[
               \sum_{\nu<\mu}|T_\nu\cap T_\mu|\le 2p^{1+6\kappa}.       \tag{2}
\]
For checking (2), the exact kernel size of two simultaneous congruences, using the Smith factors \(d_1,d_2\) of an integer representative matrix, is \(g(d_1)g(d_2)\). **A sufficient condition** is that this product be \(\le 2p^{2\kappa}\); the determinant gcd alone needs care (see immediately below).

**Precise determinant criterion.** In general \(g(d_1)g(d_2)\) can exceed \(g(d_1d_2)\). Use either the Smith product condition, or the bound \(g(A_\nu B_\mu-A_\mu B_\nu)\le2p^{2\kappa}\) **with a primitive coefficient pair** at one of the two forms, so \(g(d_1)=1\). More simply take pairwise nonproportional integer pairs with both coordinates of size at most \(p^\kappa\) and with nonzero sum of size at most \(p^\kappa\); then \(g(d_1)g(d_2)\le |d_1d_2|\le 2p^{2\kappa}\). Multiply this by the number \(\le p^{1+2\kappa}\) of pairs of labels, then sum over \(\nu<\mu\). The theorem itself uses (2) directly.

**Proposition.** For every such prescription, all sufficiently large p admit a single binary set E containing \(T=\bigcup T_\nu\), with
\[
 \boxed{\displaystyle
       \max(\text{row and column degrees of }E)\le p^{1/2+26\kappa},
       \qquad
       \|1_E\odot D(c)\|_{\rm op}\le p^{-\kappa/2}
                  \quad(c\ne0).}                                      \tag{3}
\]
All norms are counting norms. For example \(i+j,\ i+2j,\ 2i-3j\) and their arbitrary prescribed labels can be handled **jointly** for sufficiently large p. It is not enough to prove (3) for each and take the union: intersections need not inherit an operator estimate from either parent. Our argument controls overlaps in the small-Frobenius dual by a single second-moment count; it does not charge the overlap as an operator-small set.

## 2. A four-cycle estimate with a noninvertible change of variables

Write \(G(x)=p^{-1/2}\sum_{v\ne0}\chi^x(v)e_p(v)\). For \(\nu\) fixed, omit the index and set \(r=|S|\). The bound we need is
\[
 \|D[T_\nu]\|_{S_4}^4
 \ll g(A)g(B)g(A+B)\left(\frac{r^2}{p}+
                       \frac{E_2(S)}{p^{3/2}}\right),
 \qquad E_2(S)=\#\{s_1+s_2=t_1+t_2:\ s_i,t_i\in S\}.                  \tag{4}
\]
Here \(S_j\) as a norm subscript means Schatten j. In the fourth trace put the four vertices at \((i,j),(i+d,j),(i+d,j+e),(i,j+e)\) in input-output order. Let \(s=Ai+Bj\). The four memberships are precisely \(s,s+Ad,s+Ad+Be,s+Be\in S\). For prescribed labels the differences d,e have at most \(g(A)g(B)\) choices. The number of triples \((s,d,e)\) with \(d=0\) or \(e=0\) is at most \((g(A)+g(B))r^2\).

For fixed \((s,d,e)\), set \(x=i-j\). The count of the original index pairs is
\[
          \#\{i:(A+B)i=s+Bx\}
           =\sum_{l=0}^{g(A+B)-1} e\!\left(l(s+Bx)/g(A+B)\right).
\]
Thus one meets at most \(g(A+B)\) complete sums in x with **arbitrary additive twist on \(\Gamma\)**, of
\[
          \overline{G(x)G(x+d-e)}G(x+d)G(x-e).
\]
Only the individual conditions \(d\ne0,\ e\ne0\) in \(\Gamma\) matter; their product need not be nonzero. Under these individual conditions the two pairs \(\{0,d-e\},\{d,-e\}\) are disjoint as multisets, even if a pair has repeated entries. The twisted sum is \(O(\sqrt p)\) by [the numerical Katz input in R87c §1, (2)](../../round87/lead/six-cycle.md): write the twist as \(\chi^x(t)\) with \(t\ne0\), expand the four Gauss sums and use orthogonality to impose a fixed product ratio. The factor is \(m/p^2\) times a sum of size \(\le 2p^{3/2}\). Otherwise use m. Multiplying by \(p^2/m^4\) gives (4). In particular the method does not divide indices by 2 modulo \(p-1\) or assume that A and B are units.

Since \(E_2\le r^3\), (4) gives \(O(p^{3\kappa/2})\) in \(S_4\) per list. If \(l_{ji}\) counts membership in the lists, \((l_{ji}-1)_+^2\le l_{ji}(l_{ji}-1)\). Hence the error in adding the list matrices is at most \(O(p^{3\kappa})\) in Hilbert–Schmidt norm by (2). The triangle inequality yields
\[
                         \|D[T]\|_{S_4}\ll p^{3\kappa}.               \tag{5}
\]
The maximum degree of T on either axis is at most \(p^{1/2+3\kappa}\).

## 3. Dual construction and rounding

We give the changes to [batch29 §§2–3](../../community/batch29/universal.md) explicitly. Let C be a dual witness, nuclear norm at most 1. For each C it suffices to exhibit a fractional W, \(0\le W\le1\), equal to 1 on T, row and column sums at most \(p^{1/2+25\kappa}\), with
\[
                \Re\operatorname{tr}(C^*D[W])\ll (\log p)^2 p^{-\kappa}.
                                                                        \tag{6}
\]
As usual \(D[W]\) denotes the multiplier W. Factor \(C=UV^*\) with both Frobenius norms at most 1 by splitting the singular values. Dyadically group the row lengths of U and V down to \(p^{-5}\). For smaller rows or columns take only T, with \(O(p^{-7/2})\) total absolute cost. Within a block of sizes a and b, \(N=ab\), use C to denote the zero-padded restriction. Its nuclear norm is at most 1. The maximal entry is \(\le 4/\sqrt N\), and the nuclear norm of \(C^{\circ2}\) is \(\le4/\sqrt N\) by tensoring individual rows (as in batch29).

**A long side.** Suppose \(b_0=\max(a,b)>p^{1/2+24\kappa}\). If \(F^2=\|C\|_F^2\le p^{-16\kappa}\), take only T. The absolute value is at most
\[
               \|C\|_{S_{4/3}}\|D[T]\|_{S_4}
                    \ll F^{1/2}p^{3\kappa}\le p^{-\kappa}\,O(1).
\]
Here the block cut is on C, not an entrywise cut in (5). Otherwise write \(x_e=\Re(\bar C_e D_e)\). Put \(N_1=p^{1+36\kappa}\). First suppose \(N\ge N_1\). The diagonal has squared C-mass at most \(16/\max(a,b)\), negligible compared to \(F^2\). By [R88a §2 (3)](completion.md) (the complete Kloosterman sublemma of #879),
\[
 \sum |C_eD_e|^2\gg F^2/p,\qquad
 \left|\sum(\bar C_eD_e)^2\right|\ll(pN)^{-1/2}\le p^{-1-18\kappa}.
\]
It follows that \(\sum x_e^2\gg F^2/p,\ |\sum x_e|\le1\) by unitarity, and, putting \(Z=\sqrt{N/p}\),
\[
 \sum |x_e|\gg p^{-16\kappa}Z,\quad
 \sum_{e\in T}|x_e|\ll p^{1/2+3\kappa}Z/\max(a,b).
\]
Indeed \(\max|x_e|\le8/\sqrt{Np}\) and T has the stated degrees. Since \(Z\ge p^{18\kappa}\), at least a constant times \(p^{-16\kappa}Z\) of negative mass is available outside T. In this block give every negative entry outside T the weight \(\theta=p^{1/2+23\kappa}/b_0\), and the other outside entries zero. This is admissible, the signed contribution is nonpositive and every line pays at most \(p^{1/2+23\kappa}\) in additions.

When \(N<N_1\) in this same long-side case the angle estimate is not always effective. We use the thin-block idea from [batch29 near-degree §2](../../community/batch29/near-degree.md). Let \(T_*=\sum_{e\in T}|x_e|\) and \(A_*=\sum_e|x_e|\) within the block. At \(T_*\le p^{-\kappa}\) take just T. Otherwise Cauchy on at most \(p^{1/2+3\kappa}N/b_0\) targets, with \(|x_e|\le 8/\sqrt{pN}\), gives
\[
 T_*^2\le 8 p^{1/2+3\kappa}\sqrt{N/p}\,A_*/b_0
           \le 8p^{1/2+21\kappa}A_*/b_0.
\]
Thus \(A_*\gg p^\kappa\) and \(T_*/A_*\ll p^{-\kappa}\theta\). As \(|\sum x_e|\le1\), spending the same weight \(\theta\) on all outside negatives works again.

**Both sides short, \(b_0\le p^{1/2+24\kappa}\).** If \(N\le p^{1-128\kappa}\), the target alone costs \(O(p^{-64\kappa})\) by Hilbert–Schmidt. Otherwise assume \(p^{1-128\kappa}<N\le p^{1+128\kappa}\). While the current graph of T has \(\ge p^{1-128\kappa}\) edges, at least one constituent slant meets that graph in \(\ge p^{1-129\kappa}\) edges. Apply the neighbourhood extraction of [R88a §4](completion.md) to these edges, with its parameter now \(k_0=16\kappa\). Its combinatorial hypotheses hold: \(N\le p^{1+16k_0}\), edges \(\ge p^{1-16k_0}\), degree \(\le p^{1/2+k_0}\). Thus on the first side it finds \(|U_1|\ge p^{1/2-53 k_0}\), and for each \(x,y\in U_1\) at least \(p^{3/2-494k_0}\) triples \(z,j,k\) giving a four-step path \(x,j,z,k,y\). We now use the chosen slant's four labels:
\[
 A(x-y)=(Ax+Bj)-(Az+Bj)+(Az+Bk)-(Ay+Bk).
\]
For fixed \(x,y\), any ordered label quadruple arises at most \(g(B)^2g(A)\) times by solving for \(j,z,k\) in order. A difference value after multiplication by A has at most \(g(A)\) preimages. Hence
\[
               |U_1-U_1|\le p^{1/2+498 k_0+4\kappa}
\]
using the same bound on the number of possible quadruples. The argument on the other side interchanges A,B.

Remove this entire first-side set and repeat, using the entire remaining target graph afresh at each step. There are at most \(p^{86 k_0}\) steps because the initial sizes, if a first step is needed, are each at most \(p^{1/2+33 k_0}\) by the product and degree bounds. Independently restart the extraction for the second axis. Fill the cross product of the two unions with weight 1, and outside that product take just the targets. At most \(2p^{1-128\kappa}\) such targets remain. For each extracted U the function \(w_U(x)=|U|^{-1}\sum_{y\in U}1_{U-U}(x-y)\) is 1 on U, with Wiener norm \(\le\sqrt{|U-U|/|U|}\) and maximal normalized Fourier coefficient at most \(|U-U|/m\). Thus the two-axis result in R87d applies. Restricting back to the **two** axes is contractive. By Cauchy across the disjoint sets on each side the total block cost is
\(O(p^{86 k_0-\sigma_*}+p^{-64\kappa})\).
The count of additions per line in this block is at most \(p^{1/2+24\kappa}\).

**Conclusion.** Summing the dyadic blocks proves (6) and its degree budget. Real convex separation from the operator-norm ball now supplies **one** W for all vectors with that operator bound, since the real dual norm is the nuclear norm. As in batch29 §3, round entries independently with means W. The variance sum on either axis is at most \(v=4p^{-1/2+25\kappa}\), entries of the centered error M have absolute value at most \(2/\sqrt p\), and \(\mathbb E\operatorname{tr}((MM^*)^k)\ll_k p v^k\). Indeed each nonvanishing closed bipartite walk has every edge repeated; keep the variance on each spanning-tree edge, bound all other factors by the sup norm and sum off the leaves. For \(k=6\) the probability of \(\|M\|>p^{-2\kappa}\) tends to zero. The elementary exponential moment of each degree gives maximum degree at most twice the stated fractional budget with probability tending to one. Targets survive. Since \(D(c)_{ji}=\chi^{j-i}(c)D_{ji}\), this same binary choice proves (3) in every nonzero frequency.

## 4. Real rows: all eligible primes at once

Take exactly the complete unit numerator rows of [R87c §3](../../round87/lead/six-cycle.md), with the original [R83 conductor cut](../../round83/lead/conductors.md), [R84b](../../round84/lead/quotients.md) and a bounded list of [R86 low-order slant exclusions](../../round86/literature/slanted-order.md) of fixed positive gap. We do **not** assume the optional matchings or collars from R87c–e or R88a have already been removed. To each \(p\parallel q\), \(p>\exp((\log\log X)^2)\), assign **any** family satisfying (1)–(2); that family may depend measurably on the full row and displacement \(\beta\). Empty is allowed. Take the p-completion \(E_p\) from (3), with lexicographic tie breaking, and remove every edge for which at least one local label pair belongs to its \(E_p\). This is one binary mask. For fixed prescriptions it works for all vectors and in both orientations. To use differently prescribed bands for the two orientations, take their union first, checking (1)–(2) on the aggregate.

Put \(L=\log X,\ \ell=\log L,\ \mathfrak S_2=2\prod_{r>2,\ r\ {\rm prime}}(1-(r-1)^{-2}),\ H=\mathfrak S_2X/L^2\). On \(X<n\le 2X\) use the actual prime indicator P and
\[
  f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{(.46,\infty)}
\]
where \(F_I\) marks products of two distinct primes with the smaller prime's base-X logarithm in I. The true two high-frequency inputs are the unitary character coefficients of \(LP,Lf'\) including the [R82b correction](../../round82/lead/signed-arcs.md). At each complete row the scalar has the matrix \(D^{(q)}_{\xi\chi}=\phi(q)^{-1}\sum_{u\in U_q}\chi(u)\bar\xi(u)e_q(-hu)\) and the extra unit factor \(e(-h\beta)\) for \(h=\pm2\). By CRT its p-factor is D at \(c=-h(q/p)^{-1}\not\equiv0\pmod p\). **No primality transfer through an unweighted integer interval is used.**

For completeness here is the intersection argument. At an eligible p, multiplication by the old order tests costs only \(p^{o(1)}\) on the selected norm: an order-divides indicator is an average of separated unit phases, and the fixed number of exact-order unions use \(O(\tau(p-1)^{O(1)})\) such contractions by Möbius inversion. Hence the old good factor intersected with \(E_p\) has norm \(O(p^{-\kappa/3})\). Independently the old good factor has norm \(\le1+O(p^{-c_0})\) by the R86 result with fixed gap exponents. The new survivor consequently has norm at most \(1+O(p^{-c_1})\) for some \(c_1>0\). Its degree loss as a fraction of all local columns or rows is \(O(p^{-1/2+26\kappa})\). For the full tensor the lost fraction is at most the sum of these local fractions, measured against **all** coordinates, not against the unknown signed mass.

Order eligible primes and take first hit. In the two joint R83 divisor expansions (m,k cutoffs there), a local prime \(l\mid[s,t]\) is forced diagonal or principal, still bounded by \(1/(l-1)\) after any further deletions; its total nonempty coefficient allowance is 8. Unforced factors are the good, selected or surviving operators just bounded, or unitaries at passive places. Individual axis projections are contractions. A parity condition, if actually needed, follows by taking a half-sum or half-difference of the two signs; we do not suppress the odd component of a directed scalar. Consequently the entire changed operator has norm bounded by
\[
 \prod_{l>2,\ l\parallel q}\left(1+\frac8{l-1}\right)
 \prod_{p\ {\rm eligible}}\left(1+O(p^{-c_1})\right)
 \sum_{p\ {\rm eligible}} O\!\left(p^{-\kappa/3}+\frac8{p-1}\right)
      \ll \ell^{O(1)} L \exp(-c_2\ell^2)
\]
with a fixed \(c_2>0\); here split the first product at L and apply Mertens. This avoids a global \(q^{o(1)}\) loss on small eligible primes. The same proof works down to \(p>L^{C}\) with a fixed sufficiently large C (in terms of the exponents) for an \(o(L^{-1})\) norm bound, keeping the older order masks only where their original proof allowed them.

Both integrated squared norms are \(O(XL)\) by R83 (3) and R84b. The change in the complete numerator integrals, taking absolute values after the numerator sum, is \(O_A(XL^{-A})\) for every fixed A at the displayed exponential cutoff. If the [R86 sparse graph](../../round86/literature/gauss-graph.md) was removed first, charge its intersection with the entire new binary union **once** by its entrywise allowance, giving \(o(X)\). Dividing by \(L^2\) gives \(o(H)\) in the original count.

**Boundary.** Bands such as \(i-j\) do not satisfy (1); the free variable in (4) would cease to run over the multiplicative character group. There is no estimate here for independent phases on each prescribed edge, for the target alone, or for repeated use on an arbitrary pre-erased table. In fact all \(p-1\) product labels give a unitary matrix and cannot all be erased at small operator cost. The full complementary arcs and the unproved one-sided condition \(\liminf R_{f'}\le .71512\) remain.
