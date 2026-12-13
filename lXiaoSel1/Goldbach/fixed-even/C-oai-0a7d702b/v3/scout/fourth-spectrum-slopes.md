# Fourth moments of the true rows and two short affine slopes

12 December 2026. Local paper deduction by erh in batch 58. Independent review pending. This uses the additive-energy and residue-cube construction in the pinned TwoPoint source and a local sieve square for an eight-plane extension. The gain is in **variance around the actual arithmetic mean**. The necessary upper estimate for that mean is open. No upstream headline claim or proof build is assumed.

## 1. Statements on the original C4 sample

Keep [the exact C4 law](../deep/short-list.md), [its review](../deep/audit-short-list.md) and [the two positive tables](../deep/positive-graph.md). Here \(L=\log N,\ H=N/2,\ S=2C_2\prod_{\ell\mid N,\ell>2}(\ell-1)/(\ell-2)\) for even \(N\), \(C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\), with \(\ell\) prime. Thus \(1\ll S\ll\log\log N\), by Mertens and splitting the primes of \(N\) at \(\log N\). Fix \(a>0\) sufficiently small. Take all prime labels \(q\nmid N,\ N^a<q\le N^{1/2-a}\), in dyads \([Q,2Q)\). Use the **original** \(B_q=A_q+H/(qL^2), B=\sum B_q\), so
\[
 B_q\asymp_a H/(qL),\qquad B\asymp_a H/L,\qquad \mu_q=B_q/B\ll_a1/Q.
\]
These size bounds are the input in [positive-graph §2](../deep/positive-graph.md). No change of denominators to empirical prime counts is made.

At slot \(k\) let \(v=N-qk\). Keep the full squared weight \(w^*_{qk}\) of [marked-prime-errors](marked-prime-errors.md), bounded by \(O_a(1)\) by the number of factors. It includes \(k>0\) squarefree, \(P^-(k)>q\) and \(v\in[N/4,3N/4]\), with no extra unit restriction. Every subset of the prime factors of \(qk\) contributes its original signed coefficient **inside** the square. Put
\[
 P_{qk}=w^*_{qk}\theta(v)/S,\qquad
 M_{qk}=w^*_{qk}C_y1_{P^-(v)\ge y}/S,\qquad
 G_{qk}=w^*_{qk}\Lambda(v)/S-M_{qk},
\]
where \(\theta(v)=1_{\mathbb P}(v)\log v,\ y=e^{L^{1/10}},\ C_y=\prod_{\ell<y}(1-1/\ell)^{-1}\). Entries outside the support are zero. On each dyad choose any prime \(2H/Q<p<4H/Q\) and write
\[
 D=L^4W/S^2,\quad 1\le W\le L^4,\qquad m=\lceil pD/Q\rceil .
\]
Thus \(2Q<p\), all valid slots are \(<p\), and \(1\le m\le p\) for large \(N\). All four coefficients in the block are independent, \(A,C\) uniform on \(0,\ldots,m-1\) and \(b,d\) uniform on \(\mathbb F_p\). Use independent blocks. Set \(k_q=[Aq+b]_p,\ j_q=[Cq+d]_p\) with least representatives. For \(F,F'\) from these tables or \(P-M\) put
\[
 Z_Q(F,F')=\sum_{q\ {\rm in\ block}}\frac{p^2}{BB_q}1_{k_q\ne j_q}
                      F_{qk_q}F'_{qj_q},\qquad Z=\sum_Q Z_Q .
\]
Then
\[
 \boxed{\operatorname{Var} Z_Q(F,F')\ll_a\frac{S}{W L^3},\qquad
        \operatorname{Var} Z(F,F')\ll_a\frac{S}{W L^2}.}                 \tag{1}
\]
For \(M,M\) alone one may replace \(L^3,L^2\) in these denominators by \(L^{3.9},L^{2.9}\) respectively. Relative to [positive-graph (5)](../deep/positive-graph.md) the ratios of upper bounds for \(PP,PM,MM\) are respectively \(S/L^2,S/L^{1.1},S/L^{1.1}\). For \(GG\) the old total upper bound was \(O_a(1/W)\). The signs are
\[
 Z(P-M,P-M)=Z(P,P)-Z(P,M)-Z(M,P)+Z(M,M).
\]
In \(Z(G,G)\) the proper powers are retained. The variance bound is direct on that table, with no independence assumed between the four signed contributions.

Exactly,
\[
 \mathbb E Z=\sum_q\frac{(\sum_k F_{qk})(\sum_jF'_{qj})-\sum_k F_{qk}F'_{qk}}{BB_q}.
                                                                    \tag{2}
\]
Thus \(GG\) still has mean \(J^\sharp\) of [short-list (1)](../deep/short-list.md). The old sufficient thresholds \(1/9\) for the signed mean and \(16/9\) for the positive mean retain all their original arithmetic assumptions. They do not follow just from the variance calculation.

## 2. The fourth moment with a common reflected intercept

Use the normalized transform \(\widehat f(h)=p^{-1}\sum_{k\bmod p}f(k)e_p(-hk)\), \(e_p(v)=\exp(2\pi i v/p)\). For each label take \(f(k)=pF_{qk}/B_q\). Write \(T_P=T_G=T_{P-M}=L^2/S,\ T_M=L^{1.1}/S\). Uniformly in every such label,
\[
 \|f\|_\infty\ll_a T_F,\qquad
 \sum_h|\widehat f(h)|^4\ll_a1,\qquad
 \mathbb E_k |f(k)|\ll_a1,\qquad
 \sum_h|\widehat f(h)|^2\ll_a T_F .                                    \tag{3}
\]
Here the transforms are summed over **all** frequencies, including zero. The first assertion follows from the definitions. For each positive row the fourth moment entails the mean bound by its zeroth frequency, and then Parseval and the pointwise bound give the last estimate.

For the fourth moment use
\[
 \sum_h|\widehat f(h)|^4
 =p^{-3}\sum_{k_1+k_2\equiv k_3+k_4\bmod p}
    f(k_1)f(k_2)\overline{f(k_3)f(k_4)}.                                \tag{4}
\]
This is the finite-group version of the collision calculation at TwoPoint/Bounds/RoughFourier.lean:101–133. In the pinned checkout all referenced source paths in this proof are relative to math/lean/OAI/NumberTheory. The source applies continuous-circle orthogonality, with integer equality. Here (4) follows by expansion and ShortEgyptian/FiniteFourier.lean:12–20. The step from four integers to a cube is TwoPoint/Bounds/RoughSieveCounts.lean:70–127. To handle congruences, for \(\kappa=-1,0,1\) use three integer representatives \(k_i\in[0,p)\) and the four forms
\[
 L_1=k_1,\quad L_2=k_2,\quad L_3=k_3,\quad
 L_4=k_1+k_2-k_3+\kappa p.
\]
All congruences in (4) occur in this union. Drop the requirement \(0\le L_4<p\) after retaining the necessary residue tests. The two constraints on each \(L_i\) require an extension of the cited four-form test.

Let \(z=p^{\min(.001,a/2)}\), so eventually \(17<y<z<q\). For each prime \(17<\ell<z\) remove \(L_i=0\bmod\ell\) for all four \(i\). For \(P\) also remove \(L_i=N/q\bmod\ell\) throughout that range. For \(M\) make the second removal only for \(\ell<y\). Every contributing tuple survives, since \(v\ge N/4\) on support and \(q\) is invertible modulo all sieve primes. Two conditions on the same \(L_i\) coincide precisely at \(\ell\mid N\) when both are active. Two different coefficient vectors have rank two over every prime field. In particular, translating the last form by \(\kappa p\) changes no pairwise intersection size. If \(g_\ell\) denotes the fraction of the residue cube removed, then
\[
 g_\ell=\frac{4+4\,1_{\ell<z_1,\ \ell\nmid N}}{\ell}+O(\ell^{-2}),
 \quad 0<g_\ell\le8/\ell,\qquad z_1=z\ (P),\quad z_1=y\ (M).
\]
This follows from the union bound and its first subtraction of pairwise intersections of the distinct planes. There is no need to assume independence of all eight events. Mertens and \(S\) give
\[
 \prod_{17<\ell<z}(1-g_\ell)\ll
 \frac{S^4}{(\log z)^4(\log z_1)^4},                                    \tag{5}
\]
since the exceptional loss at the primes of \(N\) is at most a constant times \(\prod_{\ell\mid N,\,\ell>2}(1-1/\ell)^{-4}\ll S^4\).

Here are details of the sieve bound used with (5). They apply to any collection of the indicated residue events. Let \(R=p^{.05}\). Use squarefree divisors of the sieve primes, \(g(d)=\prod_{\ell\mid d}g_\ell\), \(h(d)=\prod_{\ell\mid d}(g_\ell/(1-g_\ell))\) with the fraction taken separately at each prime. Define \(G_R=\sum_{d\le R}h(d)\) and choose real \(\lambda_d\) by
\[
 \sum_{d\le R,\,u\mid d}g(d)\lambda_d=\mu(u)h(u)/G_R.
\]
All sums here use only the squarefree support. Inverting gives \(\lambda_1=1,\ |\lambda_d|\le h(d)/g(d)\le d\), since each \((1-g_\ell)^{-1}\le\ell\). With \(1_d\) denoting failure of the sieve test at **every** prime of \(d\), survivors have \((\sum_{d\le R}\lambda_d1_d)^2=1\). The expanded main density equals \(1/G_R\), by
\(g([d,e])=g(d)g(e)\sum_{u\mid d,\,u\mid e}1/h(u)\). Under the full normalized Euler weights \(h\), expected log divisor is \(\sum g_\ell\log\ell\le8\log z+O(1)\), eventually \(<.01\log p\). Thus \(G_R\) is at least a fixed fraction of \(\prod(1-g_\ell)^{-1}\).

The CRT gives exactly \(t^3g(t)\) failed residue triples for a modulus \(t=[d,e]\le R^2\). Each class has \(p^3/t^3+O((p/t)^2)\) representatives in the cube, since \(t<p\). Hence the error for one modulus before weighting is \(O(p^2t)\). The crude sum over ordered \(d,e\) is \(O(p^2R^6)=O(p^{2.30})\). The survivor count is therefore
\[
 \ll p^3 S^4/((\log z)^4(\log z_1)^4)+p^{2.30}.
\]
Applied to (4), \(\log z\asymp_a L\), \(\log y=L^{1/10}\) and the four factors of the sup bound in (3) cancel the four density factors. The result is \(O_a(1)\). This is the part that gains from the **actual** sieve support. Simply bounding each entry by its maximum without retaining the cube conditions would lose powers of \(L\).

For the proper-power correction to \(P\), every row has \(O(\sqrt N L)\) possible values and distinct \(k\) give distinct \(v\). The normalized correction is \(O_a(L^2/S)\) pointwise, so its mean square is \(N^{-a+o(1)}\), since \(p\gg N^{1/2+a}\). Its Fourier fourth sum is at most the square of its Fourier second sum. This proves (3) for \(G\) by triangle, and also for \(P-M\). No primality condition was imposed on the labels of the correction beyond the original support.

## 3. A restricted-frequency estimate

Let \(1\le m\le p\). For independent uniform \(A,C\) on \(0,\ldots,m-1\), define
\[
 D_{h,g}=p\max_{z\in\mathbb F_p}\Pr(hA+gC=z)\qquad((h,g)\ne(0,0)).
\]
Always \(D_{h,g}\le p/m\) by fixing one coefficient. If \(hg\ne0\), put
\[
 \ell(h,g)=\min\{\max(|u|,|v|):(u,v)\in\mathbb Z^2\setminus\{0\},\
                      hu+gv\equiv0\bmod p\}.
\]
Then
\[
 D_{h,g}\ll 1+p/m^2+p/(m\ell(h,g)).                                   \tag{6}
\]
If \(\ell\ge m\), every fiber has at most one point. Otherwise take a minimizing vector \(w\) and subtract one fixed point of that fiber from all its points. The determinants against \(w\) are multiples of \(p\) since both vectors are in the same one-dimensional kernel modulo \(p\). They have modulus at most \(2m\ell\). Thus at most \(1+4m\ell/p\) lines occur. On one line the coordinate corresponding to a largest component of \(w\) separates distinct points by at least \(\ell\), by minimality and parallelism. This gives at most \(1+m/\ell\) points per line. Multiplying proves (6). Both components of \(w\) are nonzero when \(\ell<p\) and \(hg\ne0\).

Given two rows \(f,f'\) obeying (3), put \(X_h=|\widehat f(h)|^2,\ Y_g=|\widehat {f'}(g)|^2,\ T=T_F,\ T'=T_{F'}\). For \(1\le R<p\),
\[
 \sum_{hg\ne0} X_hY_g/\ell(h,g)\ll_a R+TT'/R.                        \tag{7}
\]
Indeed for each fixed integer vector with both components nonzero and norm \(l\le R\), the relation specifies a single ratio \(g/h\in\mathbb F_p^\times\). The sum of \(X_hY_g\) on this ratio is bounded by the product of the two fourth-moment square roots by Cauchy, hence \(O_a(1)\). There are at most \(8l\) integer vectors on that shell. Summing after division by \(l\) gives \(O_a(R)\). Longer minimal relations cost at most \(\sum X\sum Y/R\). Overcounting a ratio in this upper bound is harmless. This bound can fail for general tables with only the second-moment hypothesis.

Take \(R=\sqrt{TT'}\), allowed for the rows here. By (6)–(7), including the two axes separately using \(X_0,Y_0\ll_a1\),
\[
 \sum_{(h,g)\ne(0,0)}D_{h,g}X_hY_g
 \ll_a (1+p/m^2)TT'+(p/m)(T+T'+\sqrt{TT'}).                           \tag{8}
\]
For C4, \(m\gg N^{2a}\) and \(m/p\le D/Q+1/p\ll_a N^{-a}L^8\). Hence \(TT'(1/m+m/p)\ll_a T+T'\). This absorbs the first term into \(O_a((p/m)(T+T'))\). If \(m\) is very small in a different application the \(p/m^2\) term must be kept.

## 4. Completion, the deletion and the size of a useful seed set

For an arbitrary fixed table \(K_q\) on \(\mathbb F_p^2\) use the transform normalized by \(p^{-2}\). With integer representatives for the slopes as above and arbitrary labels modulo \(p\) of multiplicity at most \(M_0\), intercept orthogonality gives
\[
 \operatorname{Var}\sum_q\mu_q K_q(k_q,j_q)
 = \sum_{(h,g)\ne(0,0)}\mathbb E_{A,C}
   \left|\sum_q\mu_q\widehat K_q(h,g)e_p(q(hA+gC))\right|^2
 \le M_0\sum_q|\mu_q|^2\sum_{(h,g)\ne(0,0)}D_{h,g}|\widehat K_q(h,g)|^2 .  \tag{9}
\]
Indeed bound the probability of each projected frequency by \(D_{h,g}/p\), sum its nonnegative square over the whole field, and apply orthogonality. At each residue the square of the combined coefficient is at most \(M_0\) times the sum of its individual squares. Formula (2) comes from the omitted zero frequency and uniformity of the two slots for each fixed label. The field sum in (9) has only the ordinary diagonal if \(M_0=1\). The gain comes from bounding the cost of **each projected frequency before this completion**.

Here take \(K_q(k,j)=1_{k\ne j}f(k)f'(j)\). The full tensor term is bounded by (8). For the diagonal table \(K^\circ(k,j)=1_{k=j}f(k)f'(j)\), Parseval gives
\[
 \sum_{h,g}|\widehat K^\circ(h,g)|^2=p^{-2}\sum_k|f(k)f'(k)|^2
                      \ll_a p^{-1} T^2(T')^2.
\]
Even at \(D_{h,g}\le p/m\) this term fits the earlier bound. Apply the squared triangle inequality when subtracting it. This step is an error estimate for the variance. The diagonal is still removed **exactly** in (2).

For C4, \(M_0=1\) and \(\sum_{q\in[Q,2Q)}\mu_q^2\ll_a1/(QL)\) by the prime label count. Equations (8)–(9) give
\[
 \operatorname{Var}Z_Q\ll_a (T+T')/(DL)
\]
because \(p/m\le Q/D\). Independence of the \(O(L)\) dyads proves (1). For the original pieces of length at least \(Q/(DL^9)\), their omitted complement still costs \(O_a(L^{-3})\) deterministically in total. In fact there are \(O(1+D)\) pieces per block, and each sampled entry has absolute contribution \(\ll_a L^5/Q\). On the retained pieces the arguments are exactly
\[
 N-Aq^2-(b-ip)q,\qquad N-Cq^2-(d-jp)q
\]
for the appropriate integer wrap indices \(i,j\). Degenerate linear or constant cases remain included. Trimming depends on the seed, so it is applied **after** (9) and never folded into its fixed tables.

Consequences, using the original first moments in [positive-graph (3)](../deep/positive-graph.md) and [short-list §4](../deep/short-list.md):

* For \(W=L^4\), at a central miss, after choosing \(a\) sufficiently small for a given fixed \(\epsilon>0\) and then \(N\) large, \(\Pr\{Z_{\rm long}(G,G)\le1/9-2\epsilon\}\ll_{a,\epsilon}S/L^6\). A lower bound \(L^{-6+\tau}\) on this event at each such miss for a fixed \(0<\tau<6\) would suffice.
* For \(W=L^4\), each \(PP\) block has probability \(O_{a,c}(S/L^5)\) of falling a fixed \(c/L\) below its mean. The independent positive-block argument still gives the same order \(\exp(-c_{a,\epsilon}L\log L)\) for a fixed global deficit. In the conditional-mean version, however, **any** block events \(E_Q\) in their own coefficient spaces with \(\Pr(E_Q)\ge L^{-5+\tau}\) for fixed \(0<\tau<5\) satisfy
\[
 \left|\sum_Q\mathbb E(Z_Q(P,P)\mid E_Q)-\sum_Q\mathbb E Z_Q(P,P)\right|
 \ll_a L\sqrt{(S/L^7)L^{5-\tau}}
 =O_a(\sqrt S\,L^{-\tau/2})=o(1).                                      \tag{10}
\]
Use Cauchy separately in each block. The deterministic trimming estimate also holds for the sum of these conditional means. A sum at most \(16/9-\epsilon\) for the long conditional means would exclude a miss. Previously the density threshold used \(L^{-3+\tau}\).

Both criteria still require joint arithmetic information about genuine reflected primes for fixed \(N\). A single adaptive seed or one unsifted quadratic phase bound cannot certify either. In particular, a gain in (9) does not make the mixed **mean** negligible. The two means \(PM,MP\) on a miss are each \(4/3+o_*(1)\), with a minus sign in the signed linear combination.

## 5. A separate application to common-cofactor rows

Use now [jordan-tail §1](../round2/jordan-tail.md): \(N=2x,\ L=\log x,\ \Pi=x/(2L),\ X_r=x/r,\ u_r=\log X_r/L\). Fix \(s\ge1,\ 0<d_0<\nu\le .1663\), and only rows with \(d_0<u_r\le\nu\). Let
\[
 \mathcal P_r=(X_r/2,X_r]\cap\mathbb P,\quad m_r=|\mathcal P_r|,\quad
 a_{rk}=\theta(N-rk)/S,\quad J_s(r)=\prod_{\ell\mid r}(1-\ell^{-s/L}),
 \qquad A_s(r)=(1-e^{-su_r})J_s(r).
\]
The target is the normalized positive ordered pair
\[
 \Pi^{-1}Q_s((d_0,\nu])=\Pi^{-1}\sum_r \frac{A_s(r)}{m_r}
                        \sum_{k,j\in\mathcal P_r,\ k\ne j}a_{rk}a_{rj}.   \tag{11}
\]
Omit empty rows, and rows with \((r,N)>1\) which vanish since every prime divisor shared with \(r<x\) divides \(N-rk\ge x\). On each dyad \(U\le X_r<2U\) take a prime \(2U<p<4U\), two independent uniform intercepts modulo \(p\) and two independent uniform slopes from \(0,\ldots,m-1\), with
\[
                m=\lceil L^2W/S\rceil,\qquad 1\le W\le L^4 .
\]
The coefficients are shared across that dyad and independent between dyads. Use labels \(r\bmod p\). In each row put
\[
 D_r=\prod_{\ell\mid r,\,\ell>2}\frac{\ell-1}{\ell-2},\quad
 f_r(k)=\frac{p\,1_{k\in\mathcal P_r}a_{rk}}{m_rD_r},\qquad
 \mu_r=\frac{A_s(r)m_rD_r^2}{\Pi}.
\]
Sample \(K_r(k,j)=1_{k\ne j}f_r(k)f_r(j)\) in (9). The expectation of the total is (11) exactly, even if the label is zero or repeated. The total variance is
\[
                         O_{s,d_0,\nu}(1/W).                            \tag{12}
\]
Only the length of the allowed initial slope interval is \(O(L^2W/S)\). The labels here can be much longer than one period of the field. There is no assertion that the whole dyad has only this many quadratic arcs.

To prove (12), \(p\asymp U,\ m_r\asymp_{d_0}U/L\) by the prime number theorem, and \(f_r\ll_{d_0}L^2/(SD_r)\). In the sieve of §2 take \(z=p^{.001}\). Every active \(k\) is a prime larger than \(z\), and \(N-rk\) is also prime and larger than \(z\). At \(\ell\mid r\) the second exclusion is now absent, while at \(\ell\mid N\) it coincides with the first. At all other sieving primes there are two distinct exclusions per coordinate. Thus (5) gains at most a factor \(D_r^4\) on its right. This is paid for by the fourth power of the row normalization, and (3) holds with \(T=L^2/S\) uniformly over retained rows. In (8) now \(T/m\le1\) and \(mT/p=o(1)\), so the same \(O((p/m)T)\) bound holds, including the diagonal. The earlier use of polynomially long slopes is unnecessary here.

For fixed \(s\), \(J_s(r)D_r^2\ll_s J_{2s}(r)\) on \(r\le x\). Indeed the local ratio of the Jordan factors is \(1+\ell^{-s/L}\ge1+e^{-s}\), which dominates the squared local factor in \(D_r\) except at a finite set of primes depending only on \(s\). Also \(\sum_{r\le R}J_{2s}(r)\ll_s R/L\) uniformly for \(x^{.7}\le R\le x\) by [the ordinary mean (B)](../round2/audit-jordan-signal.md). This uses the Möbius expansion, a split at \(\sqrt R\) and partial summation with the classical summatory Möbius bound. We obtain
\[
 \max_{r:\,X_r\sim U}\mu_r\ll_{s,d_0} U/x,\qquad
 \sum_{r:\,X_r\sim U}\mu_r\ll_{s,d_0}1/L .
\]
For the second estimate use \(r\le x/U\) and \(U\le x^\nu\). The multiplicity \(M_0\) in (9) is at most \(1+x/(Up)\ll x/U^2\). It cannot be replaced by one. Consequently the variance on a dyad is at most
\[
 \ll_{s,d_0,\nu} \frac{x}{U^2}\frac{p}{m}\,T\,\frac Ux\sum_{r:\,X_r\sim U}\mu_r
 \ll_{s,d_0,\nu} \frac{1}{W}\sum_{r:\,X_r\sim U}\mu_r .
\]
Summing gives (12). Using only the earlier \(p/m\) bound on an arbitrary bivariate table would instead cost \(O_{s,d_0,\nu}(T^2/m)\), requiring \(m\) on the scale \(L^4W/S^2\) for the same guarantee.

The fixed truncation in (11) matters. To compare to the full statistic one may use the separate bound \(O(s^2d_0)\) of [jordan-tail (2)](../round2/jordan-tail.md) and choose \(d_0\) after fixing \(s\) and the tolerance. No simultaneous limit \(d_0\downarrow0\) with \(N\), or uniformity in growing \(s\), is proved. In particular (12) does not answer the required centered upper bound for the true rows.

## 6. Scope and evidence

All sampling laws here are specified before sampling. The original C4 positive and signed weights, exclusions and endpoint cuts are preserved. Equations (4)–(9) constitute a mathematical adaptation of the pinned source, with independent counting of the additional reflected residue tests and the shortest relation in the prescribed slope interval. They are not a declaration that the source already proves (1). The direct finite Bonferroni version and the limitations of Gauss completion are separated in the batch-58 source note. No claim of priority, publication, task release or Lean validation is attached to these bounds.
