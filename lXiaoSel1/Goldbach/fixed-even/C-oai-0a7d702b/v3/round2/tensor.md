# Two slope tensors and a fixed reduction in the C4 upper bound

12 December 2026. Paper argument for batch 08. The arithmetic estimate uses [joint §§1–4](../slopes/joint.md) and ordinary sieve inputs. The tensor obstruction uses the definitions in [the price appendix](../tensor/weighted-stability.md). No Lean execution or acceptance is asserted.

## 1. The two contractions

Use the notation, unit restrictions and limits of [joint](../slopes/joint.md). Fix an even \(N\), put \(I=[N/4,3N/4]\), \(H=N/2,\ L=\log N,\ T=H/L,\ \rho=1/4-a,\ R=N^\rho/L^{B_0}\), and take \(N\to\infty\) before \(a\downarrow0\). Subscript \(a\) on a little-oh denotes the first limit and \(*\) denotes vanishing of the absolute limsup in the second. The prime \(q\nmid N\) runs from \(N^a\) (excluded) to \(N^{1/2-a}\). Write \(x_k=N-qk\in I,\ (k,N)=1\). Recall the Selberg square \(U=\sum_{e\mid\,\cdot}\beta_e\), \(Q=\sum_e\beta_e/\varphi(e)\), singular series \(S\), and \(C_N=LQ/S=4+o_*(1)\). Put
\[
 X(x)=1_{\mathbb P}(x)\log x/S,\qquad
 Y(x)=1_{\mathrm{composite}}(x)U(x)\log x/S .
\]
The weight \(w_{qk}\) is the squared profile on squarefree \(qk\) of least prime \(q\), zero elsewhere. Hence every supported \(qk\) has a unique orientation. Use the original \(A_q,V_q,B_q,B,c_{qk}=w_{qk}-A_q/V_q\) throughout, \(\mu_q=B_q/B,\ h_q=A_q/B_q\), \(r=u(X),\ y=u(Y)\) with \(u_q(F)=\sum_k w_{qk}F(x_k)/B_q\), \(v_q(F)=h_q\sum_k F(x_k)/V_q\). The variable \(G\) counts ordered central prime pairs in units of \(SH/L^2\).

Take a common global axis for slopes, padding invalid entries by zero. Form the three-way arrays **before** either slope sum,
\[
 {\cal T}_{qkj}=\frac{1_{k\ne j}c_{qk}c_{qj}}{BB_q}Y(x_k)Y(x_j),
 \qquad
 {\cal M}_{qkj}=\frac{1_{k\ne j}w_{qk}w_{qj}}{BB_q}X(x_k)Y(x_j).
\]
Their all-ones contractions are \(J(Y)\) and \(\mathbf E_\mu(ry)\). The latter diagonal is identically zero by disjointness. Equations (4), (6), (9), (10) of joint give, in \(L^2(\mu)\) for row errors,
\[
 h=1+o_a(1),\quad r+y=C_N h+o_a(1),\quad v(Y)=(C_N-1)h+o_a(1),
 \qquad \mathbf E r=(4-G)/3+o_*(1).
\]
In particular \(r,y\) have bounded second moments, \(B/T=3+o_*(1)\), and
\[
 J(Y)=\mathbf E(r-1)^2+o_a(1)
 =3+\tfrac23(1-G)-\mathbf E(ry)+o_*(1).                       \tag{1}
\]
Multiplication of \(r+y=C_N h+o_a(1)\) by \(r\) justifies the last step. We will prove
\[
 \mathbf E(ry)\ \ge\
 .0064\left(.214\,\frac{4-G}{3}-.128\right)_+-o_*(1).
                                                                    \tag{2}
\]
Thus for every \(\epsilon>0\), all sufficiently small fixed \(a\) and all sufficiently large central misses,
\[
       1/9-\epsilon\ \le\ J(Y)\ \le\ 11/3-.001 .                    \tag{3}
\]
The lower estimate is joint (1). The improvement is on the upper side only. To exclude a miss through (1) the mixed mass would have to exceed \(32/9\) by a fixed margin.

## 2. Loss of sign on the first tensor

Replace \({\cal T}_{qkj}\) by \(\sigma(k)\sigma(j){\cal T}_{qkj}\) for any global slope signs. This preserves every flattening singular value, entrywise absolute values, and the ordinary tensor price at any fixed placement by invertible local maps. It preserves optimal dyadic two-error costs **when the array being approximated is changed by these same signs**. Apply the signs to all summands, preserving both grids, residual norms and price constraints, then reverse them. An overlap against a separately fixed probe need not be preserved.

For independent fair signs the expected squared signed row sum, averaged with \(\mu\), is the diagonal of joint (10), hence \(o_a(1)\). Some choice therefore has all-ones contraction \(o_a(1)\) after the same diagonal is removed. A different explicit choice makes the contraction at least \(289/9-o_*(1)\). Set \(Z=\exp\sqrt L\). Give sign \(+1\) to \(k\) free of prime factors up to \(Z\), sign \(-1\) otherwise. Every nonzero \(w\) has positive sign. We claim uniformly in the permitted \(q\) that
\[
 v_q^{\rm rough}(Y)=\frac{h_q}{V_q}
       \sum_{k\ \mathrm{free\ of\ primes}\ \le Z}Y(x_k)=o_a(1).      \tag{4}
\]

Indeed, majorize \(Y\) by \(LU/S\). Apply even Bonferroni up to \(m\sim(\log L)^2\) to the excluded events \(\ell\mid k\) for primes \(\ell\le Z,\ \ell\nmid N\), before expanding \(U\). Since eventually \(q>Z\), CRT on the expansion and Möbius inversion of \((k,N)=1\) give rounding error at most
\[
 N^{o(1)} R^2 Z^m=N^{1/2-2a+o(1)}=o_a(K_q/L^C)
\]
for each fixed \(C\), using \(K_q=H/q\), the divisor bounds on \(\beta_e\), and \(\tau(N)=N^{o(1)}\). Terms with \(q\mid e\) contribute zero. The main term uses \(K_q\varphi(N)/N\) times a product expectation over independent uniform residues of \(k\) modulo primes \(\ell\le R,\ \ell\nmid Nq\).

Compare the indicators \(\ell\mid x_k\) in this model to the independent reference probabilities \(g_\ell=1/(\ell-1)\) for \(\ell\le R,\ \ell\nmid N\). The reference expectation of the nonnegative square is \(Q\). In the residue model each indicator for \(\ell\ne q\) has probability \(1/\ell\), with likelihood ratio at most \(1+1/(\ell(\ell-2))\). Their product is bounded absolutely. Forcing the \(q\) indicator absent, if present in the reference space, costs at most \(2\). Conditioning on \(k\ne0\bmod\ell\) for all excluded primes gives exactly \(g_\ell\) there since the residue for \(x_k=0\) is nonzero. Thus the expectation with all exclusions costs
\[
 O(Q)\prod_{\ell\le Z,\ \ell\nmid N}(1-1/\ell)
 \ll Q(N/\varphi(N))/\sqrt L.
\]
Forcing instead \(k=0\bmod\ell\) at every prime in a specified \(m\)-set \(F\) makes the corresponding indicators absent. The resulting expectation including the event probability is at most
\(O(Q)\prod_{\ell\in F}(\ell-1)/(\ell(\ell-2))\).
The Bonferroni excess is bounded by the sum of these \(m\)-fold terms, hence by \(O(Q)(O(\log L))^m/m!=o_C(QL^{-C})\). Since \(V_q\asymp K_q/S\), the bound in (4) is \(O_a(LQ/\sqrt L)+o_a(1)=o_a(1)\).

The signed row is now \(y+v(Y)-2v^{\rm rough}(Y)\). The diagonal is unchanged, so the contraction is
\[
 J^\sigma(Y)=J(Y)+4\mathbf E[yv(Y)]+o_a(1)
             =J(Y)+32+4G+o_*(1).
\]
Jensen also gives \(J^\sigma(Y)\ge((17+G)/3)^2-o_*(1)\). These two examples bound the reach of sign-invariant data alone. The changed signs do not preserve the arithmetic centering against \(D(k)\). They supply no counterexample to the genuine inequality.

## 3. A sieve estimate for arbitrary subsets of labels

Retain all slopes on the support of \(w\), or restrict the **positive** weight to composite \(k\) by multiplying by \(1_{\Omega(k)\ge2}\). Write \(w'\) for either choice,
\[
 y'_q=\sum_k w'_{qk}Y(x_k)/B_q,\qquad
 h'_q=\sum_k w'_{qk}D(k)/B_q .
\]
For every choice \(0\le b_q\le1\), even after observation of the full arithmetic table, we prove
\[
 \mathbf E[b y']\ \ge\ .0064\big(.214\,\mathbf E[b h']-.032\big)-o_*(1).
                                                                    \tag{5}
\]
The estimate counts only squarefree \(x\) whose least prime factor has exponent in \((.135,.15)\) relative to \(x\). This mark separates the argument from [the small-mark construction](c4c5.md). The admissible coefficients include arbitrary subsets of the \(q\)'s. The error is absolute and the subtraction is global. In particular (5) gives no individual-row lower bound.

Put \(a_x=b_q w'_{qk}\) on the unique support \(x=N-qk\), zero elsewhere. The total \(Z_b=\sum a_x=B\mathbf E[b h']+o_a(B)\) since \(D(k)=1+O_a(N^{-a})\) there. For every fixed \(\eta>0\) and \(F>0\),
\[
 \sum_{\substack{d\le N^{1/2-\eta}\\(d,N)=1}}
 \left|\sum_{d\mid x}a_x-Z_b/\varphi(d)\right|
 \ll_{a,\eta,F} NL^{-F}.                                            \tag{6}
\]
Here the sum on labels takes place inside the absolute value. To see uniformity use [joint §3](../slopes/joint.md) before the \(\beta_d\) multiplication and [product BV §2](../../../C-conditioned-rows.zh.md). Partition the ordered factors of \(qk\) into intervals of ratio \(1+L^{-K}\). The restriction on \(\Omega(k)\) merely selects factor counts. Sandwich the weights by box infima and suprema times the nonnegative \(b_q\), using zero as the lower bound in boundary boxes. The total difference in unconditioned mass is \(O_a(NL^{1-K}+N^{1-a}L^{O(1)})\) by the product-endpoint, ordering and Lipschitz estimates there. It pays only \(\sum_d 1/\varphi(d)\) in the main terms. Outer boxes with coincident intervals may retain labeled tuples with bounded multiplicity.

On every box put \(b_q\) on the product side and leave a different prime of \(k\) free. For conductor \(t\le L^{D_1}\) use Siegel–Walfisz on that free prime. For \(t\asymp W>L^{D_1}\), the multiplicative large sieve bound after separating \(d=tu\) is
\[
 \frac{L^{O(1)}}{\varphi(u)}
 \left(N/W+N/\sqrt{X_1}+N/\sqrt{X_2}+W\sqrt N\right),
\]
where \(X_1 X_2\asymp N,\ \min X_i\gg N^a,\ W\le N^{1/2-\eta}\).
Coprimality with \(u\) is absorbed separately into both coefficients. The principal discrepancy costs \(O_a(N^{1-a}L^{O(1)})\) by summing over prime divisors of \(d\) at least a constant times \(N^a\). Choose \(K\) first and then \(D_1\) and the small-conductor saving to cover all boxes. This proves (6) without any equidistribution hypothesis on \(b_q\). Arbitrary dependence on the last free prime would invalidate this argument.

Mark \(p=P^-(x)\), and at first keep \((\log p)/L\) in a fixed inner subinterval of \((.135,.15)\). Sieve \(x/p\) at primes below \(p\) outside \(N\), with level \(N^{1/2-\eta}/p\). The supported \(x\) are coprime to \(N\), and \(p\nmid N\). Use [Matomäki, Lemma 2](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf#page=3) in dimension one with main mass \(Z_b/(p-1)\) and density \(1/(\ell-1)\). The dimension condition follows by comparison to all odd primes. Mertens gives the product \((1+o(1))e^{-\gamma}S/\log p\), since omitted divisors of \(N\) above \(p\) have negligible reciprocal sum. For \(t=\log p/L,\ s=(.5-\eta-t)/t\) we have \(2<s<4\) for sufficiently small \(\eta\). The [linear sieve equations](https://arxiv.org/pdf/1908.08816#page=10) give \(f(s)=2e^\gamma\log(s-1)/s\). Combined moduli \(pd\) have bounded mark multiplicity in (6). Repeated prime factors after sifting cost \(O_a(N^{1-.13})\) by the uniform bound on \(a_x\) and unique orientation. Every surviving \(x\) is composite.

Let \(\mathcal A\) denote the stated squarefree marked region with exponent relative to \(x\). The inner interval ensures inclusion since \(\log x=L+O(1)\). Sum over \(p\) by the prime harmonic sum, then exhaust the interval and let \(\eta\downarrow0\) at fixed \(a\) in the lower limit. This yields
\[
 \frac{L}{SB}\sum_{x\in\mathcal A} a_x
 \ge \mathbf E[b h']\int_{.135}^{.15}
     \frac{2}{.5-t}\log\frac{.5-2t}{t}\frac{dt}{t}-o_a(1)
 \ge .214\,\mathbf E[b h']-o_a(1).                                  \tag{7}
\]
Indeed split at \(.14,.145\). The decreasing logarithm at the three right endpoints exceeds \(.451,.370,.287\) respectively, and the log widths exceed \(.036,.035,.0338\). These bounds follow from \(2(z+z^3/3+z^5/5)\le\log x\) for \(z=(x-1)/(x+1)\ge0\). Using the left endpoints in \(2/(.5-t)\) gives a lower bound exceeding \(.2155\).

## 4. Two exceptional regions charged from the opposite side

Write \(u_1=t<\cdots<u_m\) for the log prime coordinates relative to \(x\) in \(\mathcal A\). Every pair sum exceeds \(.27\) and \(m\le7\). By the uniform Selberg coefficient approximation of [joint §2](../slopes/joint.md),
\[
 U(x)=\left(A+O(a)+o_a(1)\right)^2,\qquad
 A=1-\sum_i(1-4u_i)_+=5-m-\sum_i(4u_i-1)_+.
\]
If at most two coordinates are below \(1/4\), then \(A\ge8(.135)-1=.08\). For \(m\le3\) this always applies, while \(m\ge6\) gives \(A\le-1\). If \(m=4\) and three are small, \(A=2-4u_4\). For \(m=5\), \(|A|<.08\) implies \(u_5\le.27\). It suffices to delete
\[
 {\cal B}_4=\{m=4,\ |u_4-.5|\le.02\},\qquad
 {\cal B}_5=\{m=5,\ u_5\le.27\}
\]
inside \(\mathcal A\). Let \(\nu_i\) be their ordered simplex volumes with density \(du_1\cdots du_{m-1}/\prod_i u_i\) and \(u_m=1-\sum_{i<m}u_i\).

For the first region write \(w=u_4,\ d=1-t-w\). Integrating \(du/[u(d-u)]\) between \(t\) and \(d/2\) gives \(d^{-1}\log((d-t)/t)\). Consequently
\[
 \nu_4\le\frac{.015\cdot.04\log(.25/.135)}{.135\cdot.48\cdot.33}<.0174 .
\]
For the second, the four remaining deficits \(.27-u_i\) sum to \(.08+t\le.23\). Their ordered volume in three free coordinates is at most \(.23^3/(3!\,4!)\) by permutation symmetry. At fixed \(t\), the product of the four coordinates in \([t,.27]\) at sum \(1-t\) is minimized at a vertex by concavity of the log. Two coordinates equal to \(t\) would give total at most \(2t+.54<1-t\). Three equal to \(.27\) leave \(.19-t<t\). Thus the minimizing four are \(t,.46-2t,.27,.27\) up to ordering, so
\[
 \nu_5\le\frac{.015\cdot.23^3}{144\cdot.135^2\cdot.16\cdot.27^2}
       <.006,\qquad \nu_4+\nu_5<.024 .                              \tag{8}
\]

The [earlier geometric estimate](../../../C-complete-row-slack.zh.md) charged a bad layer against an unweighted marginal, costing a factor depending on the small-factor cutoff. Here put \(\mathcal B=\mathcal B_4\cup\mathcal B_5\). Apply [product BV and the PNT change of variables, §§2–3](../../../C-conditioned-rows.zh.md) **to the factors of \(x\)** with the square on \(N-x\). The restrictions have fixed factor counts, polynomial lower endpoints and linear coordinate boundaries covered by the box argument. Expanding \(\beta_e\) costs only the divisor-weighted version there, since \(R^2\le N^{1/2-2a}\) and \((e,N)=1\). This gives
\[
 \sum_{x\in\mathcal B} U(N-x)
    =QT(\nu_4+\nu_5)+o_a(ST/L).
\]
On the support of \(a_x\), \(w_{qk}=U(N-x)+o_a(1)\) uniformly. The number of supported \(x\) in \(\mathcal B\) is \(O_a(SH/L^2)\). Indeed both \(x\) and \(N-x\) avoid primes below \(N^a\) for small fixed \(a\), so the [two-root upper sieve (8)](../../../C-complete.zh.md) applies to the interval with forms \(x,N-x\). Thus the replacement error is negligible. Drop all label restrictions by positivity of the square and \(b_q\le1\), counting each \(x\) at most once. We obtain
\[
 \frac L{SB}\sum_{x\in\mathcal B} a_x
   \le C_N\frac T B(\nu_4+\nu_5)+o_a(1)
   \le .032+o_*(1).                                                 \tag{9}
\]
This accounts for both exceptional regions uniformly in the chosen labels. On the retained region \(U(x)\ge(.08-O(a)-o_a(1))_+^2\). Apply this constant to the nonnegative retained count, using the positive part of (7) minus (9) for a lower bound and \(\log x=L+O(1)\). This proves (5).

## 5. Adaptive use and the remaining gap

For all supported slopes put \(b_q=\min(r_q/4,1)\). Then \(4\mathbf E[b h]=\mathbf E r+o_*(1)\) by \(r\le C_Nh+o_{L^2}(1)\), \(h\to1\) in norm and \(C_N=4+o_*(1)\). Since \(ry\ge4by\), (5) gives (2). At \(G=0\) the main saving is
\[
 .0064\left(.214\cdot4/3-.128\right)=.0010069333\ldots ,
\]
so the strict margin pays for both limits in (3). For composite slopes alone, (5) with the corresponding \(h'\) remains available for every selection of labels. Replacing \(h'\) by \(h\) after this restriction would need a separate estimate. Neither application changes the centering in \({\cal T}\).

The quantitative gain comes from the nonnegative mixed incidences and the reverse sieve on the two exceptional regions. Sign-invariant tensor estimates by themselves cannot give the gain in (3). For the original problem the gap to \(1/9\) remains large. This finite test settles neither the signed upper bound at that threshold nor the existence of a prime pair.
