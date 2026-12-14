# R89b · General slants, complete-row transfer and a bare-mask criterion

**Scope.** We use [R89a](derivative.md). For a single slant *at each of any number of primes* one can delete an axis-localized rectangle on its own merits and then take absolute values of individual prescribed matching totals outside it. For rows meeting a fourth-moment test and a cumulative budget one can instead delete the **bare** prescribed bands. The test is on the actual input vectors; we have no estimate here on the total mass of rows that fail it. This is not a claim of a twin-prime lower bound.

## 1. Generalizing the matching equation

Keep the R89a notation and replace \(i+j\) everywhere by \(A i+B j\), where
\[
     G=\max(\gcd(A,m),\gcd(B,m),\gcd(A+B,m))\le p^\kappa .               \tag{1}
\]
Write \(K(w)_{ji}=D_{ji}w(Ai+Bj)\). All conclusions of R89a, including the \(p^{-\kappa}\) savings and sets of size \(p^{1/2+O(\kappa)}\), hold after decreasing the permitted absolute \(\kappa\) if necessary. We check the two places requiring care.

### (a) Low-energy remainder

The following replaces [R87c (1)](../../round87/lead/six-cycle.md):
\[
       \|K(w)\|_{\rm op}^6
          \ll G^5\left(\frac{r^3}{p^2}+\frac{E_3(S)}{p^{5/2}}\right),
          \qquad r=|S|.                                             \tag{2}
\]
Indeed in that trace expansion write \(s_l=A i_l+B j_l,\ t_l=A i_{l+1}+B j_l\), \(i_4=i_1\). With all six labels fixed the two increments \(i_{l+1}-i_l\) for \(l=1,2\) have at most \(G^2\) combined choices, and the two increments \(j_l-j_1\) for \(l=2,3\) then have at most \(G^2\) combined choices. Check all remaining label identities. At fixed increments the remaining index \(x=i_1-j_1\) has multiplicity
\(\#\{i_1:(A+B)i_1=s_1+B x\}\), a sum of at most G additive twists on \(\Gamma\). For unequal multisets of Gauss exponents on the two sides, cancel common entries up to \(O(1)\) exceptional x's and apply the numerical disjoint hypergeometric bound [R87c (2)](../../round87/lead/six-cycle.md), valid with any such twist. This costs \(O(G\sqrt p)\).

For the fully paired case do not invert the system in \(s_1,s_2,s_3\) alone: a determinant involving \(A^2+AB+B^2\) would have no control from (1). Instead fix a pairing \(\pi\), put \(x_l=i_l-j_l\), and use
\[
 i_{l+1}-i_l=x_{\pi(l)}-x_l,\quad
 s_l-s_1=(A+B)(i_l-i_1)-B(x_l-x_1),\quad
 t_l-s_l=A(x_{\pi(l)}-x_l).
\]
Choose \(s_1\) first. Scan \(l=1,2,3\). At each step \(i_l-i_1\) is known. If \(x_l-x_1\) is not known, choose \(s_l\) from S and solve with B; otherwise \(s_l\) is determined. If \(x_{\pi(l)}-x_1\) is not known, choose \(t_l\) from S and solve with A; otherwise \(t_l\) is determined. Discard inconsistent choices. There are at most two paid unknowns after \(s_1\), each costing at most \(rG\). The starting pair has at most \(mG\) choices for that \(s_1\). Thus at most \(6r^3 G^3m\) terms are fully paired. Multiplying by \(p^3/m^6\) proves (2).

In R89a §3 replace the cutoff \(p^{5/2-20\kappa}\) by \(p^{5/2-30\kappa}\); the resulting remainder still costs \(O(p^{-3\kappa})\) and the number and losses of the Wiener tapers are still \(p^{O(\kappa)}\).

### (b) Positive derivatives

With \(M_h(W)\) as in R89a using the new label, its representation has
\[
    \rho_h(z)F(v)=\chi^h(z^B v-1)F(z^{A+B}v).
\]
This time partition the z's into \(8g\) equal arcs of normalized discrete logarithm, \(g=\gcd(A+B,m)\). Closure is \(Z_6^{A+B}=1\) with the same partial products \(Z_j\) as before. The arc forces \(Z_6=1\). In the adjointed and unadjointed steps respectively the character arguments are \(y_jv-1\) with
\[
 y_j=\begin{cases}
   Z_{j-1}^{A+B} z_j^{-A},&j\ {\rm odd},\\
   Z_{j-1}^{A+B} z_j^B,&j\ {\rm even}.
 \end{cases}
\]
Each ratio \(y_{2l}/y_{2l-1}=(z_{2l}/z_{2l-1})^B\), hence the required product equality. The fully paired scan and the common-entry count of R89a pick up at most \(G^3,G\) respectively. Even rotations divide all y's by a common factor, as before. On closure, \(z_6=z_5/Z_4\) and
\[
                  y_5=Z_4^{A+B}z_5^{-A},\qquad y_6=Z_4^A z_5^{-A}.
\]
Thus either the sum or reciprocal-sum equality leaves at most G choices of \(z_5\), unless \(Z_4^B=1\), which already leaves at most G choices of \(z_4\). The arc inequality costs at most \(O(G^6)\) including the sum over arcs. This proves R89a (4) with an additional \(O(G^9)\) factor.

The expansion of the positive test now involves increments d on i and e on j with \(Ad+Be=0,\ h=d-e\). Each d or e occurs with at most G partners; each h occurs at most G times since \((A+B)d=Bh\). Thus the zero-h price is at most G, and the \(3,2,6\) Hölder in R89a (9) pays at most another factor G on its right side. In that formula use \(B_e^2=\sum_j\|b_j\|^2\|b_{j+e}\|^2\). The heavy-column or heavy-row cut now costs \(O((p^{1/2-8\kappa}Gr/p)^{1/2})=O(p^{-3\kappa})\). These changes preserve every \(p^{O(\kappa)}\) budget and thus the two conclusions. No constant depending on A or B outside the displayed gcd losses is used.

## 2. Application on the same two actual vectors

Set \(L=\log X,\ \ell=\log L,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S_2X/L^2\). For \(X<n\le2X\) take the two vectors from \(LP\) and \(Lf'\), where P is the prime indicator and
\[
 f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{(.46,\infty)}
\]
with \(F_I\) the distinct-prime product indicator, smaller factor constrained on the \(\log_X\) scale. Use the complete rows of [R88b §4](../../round88/lead/multislant.md) up through the R86 slant-order deletions of fixed positive gaps, including [R82b](../../round82/lead/signed-arcs.md) corrections, [R83](../../round83/lead/conductors.md) high-leg projections and joint masks, [R84b](../../round84/lead/quotients.md), and optionally the R86 sparse graph. Do not stack other optional R87–88 deletions. The additive scalar on a complete row includes the unit derivative-independent factor \(e(-h\beta)\), \(h=\pm2\). In this section h denotes the original shift, not a character increment. Local additive frequencies at \(p\parallel q\) are \(c=-h(q/p)^{-1}\pmod p\).

Select any subset of the primes \(p\parallel q,\ p>\exp(\ell^2)\); on each take one slant as in (1) with \(|S_p|\le p^{1/2+\kappa}\). These choices may depend measurably on \(q,\beta\) and both vectors. Lexicographic choices are possible since all masks are finite. Apply Proposition A at each p, first erasing the **whole** \(V_p\times U_p\), then erasing the \(S_p\)-labels outside these rectangles. The first operation alone, and the subsequent operation, each cost \(o(X)\) on the integrated signed sum in log-weighted units, equivalently \(o(H)\) on the original count. In the second operation one may take absolute values after each local matching in each first-hit p block. This is not an absolute value inside such a matching.

Indeed the local norm paid by the whole rectangle is \(\le p^{-2\kappa}\) before old masks. The norm on the second deletion, even after giving every matching an arbitrary phase, is \(\le 2p^{-\kappa}\). Thus each unforced old-good, intermediate and last-survivor tensor factor has norm \(\le1+O(p^{-c_0})\) for fixed \(c_0>0\) by [R88b §4](../../round88/lead/multislant.md), with the fixed old order intersections costing \(p^{o(1)}\) only on these savings. Order primes and pay each deletion by first hit. At the distinguished p the phase for each local label may be chosen after the scalar of the rest of the row is combined. Keep that choice fixed in all divisor terms. The forced factor, diagonal or principal at \(l\mid[s,t]\) of the R83 joint expansion, costs at most \(1/(l-1)\) with allowance 8 as before. Thus the total norm budget remains
\[
                 \ell^{O(1)} L e^{-c_1\ell^2},\qquad c_1>0.           \tag{3}
\]
For the sparse graph use its entrywise allowance once on the combined deletion with chosen phases of modulus at most 1. The two integrated squared norms are \(O(XL)\) separately; this gives the asserted scales. With no sparse graph, one obtains \(O_A(XL^{-A})\) for every fixed A. Directed terms do not lose the odd component: any actual parity restriction uses both additive signs with their own estimates.

## 3. An alternative row test with no rectangle removal

At one selected p regroup the full unitary character coefficient vectors of the two actual lists as \(a_i\), \(b_j\) with i,j the local indices and the other CRT coordinates forming the Hilbert space. For nonzero a define
\[
 \mathcal I_p(a)=\sum_i\left(\frac{\|a_i\|^2}{\|a\|^2}\right)^2,
       \qquad\mathcal I_p(0)=0.
\]
The vectors here are taken after any common single-leg cuts, before the joint masks. Suppose at each chosen p, with fixed \(0<\delta<1/2\),
\[
 \min(\mathcal I_p(a),\mathcal I_p(b))\le p^{-1/2-\delta}.             \tag{4}
\]
At a row failing the test one can always select no prime, making no assertion on that row. With one selected p, no further condition is needed. More generally list the selected primes in increasing order \(p_1,\ldots,p_J\) and assume
\[
                  \sum_{i\le j}\log p_i\le C\log p_j\quad(j\le J)     \tag{5}
\]
for a fixed C. One per dyadic \(\log p\) interval suffices with \(C=4\). Choose \(\kappa>0\) sufficiently small in terms of \(\delta,C\) and the fixed old masks. Then removing **the union of the bare prescribed labels only**, with the same first-hit absolute-value option, costs \(o(H)\) in unweighted units.

Here is a direct argument; it also explains the cumulative restriction. In a first-hit \(p_j\)-block, earlier primes retain their bare complements. Their new norm can be as large as \(O(p_i^{2\kappa})\) by absolute Schur, since each degree is \(\le G|S|\), and the earlier good factor was already bounded. Over all previous primes this costs at most \(p_j^{3C\kappa}\) for large X. Later factors have only the old tests. On \(p_j\) the part **outside** \(V_{p_j}\times U_{p_j}\) has a \(p^{-\kappa}\) saving in (1) of R89a, which on its own need not pay the previous factors. Instead apply that proposition with parameter
\[
                    \kappa'=(5+4C)\kappa
\]
at the distinguished place, permitted since its hypotheses are weaker and we can shrink the original \(\kappa\). Its exterior estimate \(2p_j^{-\kappa'}\) survives all previous losses and the local order intersections. On the interior, the whole absolute Schur norm is \(O(p_j^{2\kappa})\), but if a is the leg in (4),
\[
 \|1_{U_{p_j}}a\|/\|a\|\le (|U_{p_j}|\,\mathcal I_{p_j}(a))^{1/4}
                              \le p_j^{-\delta/4+O(\kappa')}.
\]
Use the other axis if b is the good leg. The projection commutes with every further diagonal axis cut; all other CRT operators are on the passive indices and have already been priced by their operator norms. This is why the fourth moment only of the original leg is needed. Take \(\kappa\) small enough that the latter saving dominates \(3C\kappa+2\kappa\). Forced local terms are still at most \(8/(p_j-1)\) including their coefficient sum; the remaining forced-prime allowance is the same product as in R88b. Summing first-hit scalars using (3) and the sparse-graph and energy arguments finishes the proof.

**Finite obstructions to misreading.** A vector supported on \(\sqrt p\) coordinates with equal masses has \(\mathcal I_p\asymp p^{-1/2}\); an arbitrary vector need not pass (4). For both legs supported on the prescribed axes, the unmasked rectangular estimate is compatible with substantial cancellation between targets and non-targets there. In particular (1) of R89a does not separately give the desired estimate for their intersection. Nor do the statements here give the sign of the remaining scalar or improve the sufficient threshold .71512.
