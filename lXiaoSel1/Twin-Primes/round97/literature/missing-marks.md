# R97-L16 · Arbitrarily small fixed macro cutoffs in the **original** high kernel

**Effect.** The cutoff \(1/8\) in [L14](boundary-operator.md) and [L15](boundary-law.md) can be replaced throughout their main identities by **any fixed** \(0<\alpha<1/2\), without changing b, the radius \(u/4\), the two orders, the annulus, the target rate \(e^{-k/80}\), or the true sample. The constants below may depend on \(\alpha\). Small marks can be introduced by one or both legs of the square. Their missed terms do **not** vanish individually. We compute their full true charge and a compensating term from the initial part of the signed recurrence.

## 1. Statement

Use the true brackets, \(H=\mathfrak S_2 X/\log^2 X,\ h\in\{+2,-2\}\) fixed, and definitions of L14–15 and [R97ℓ](../lead/annulus.md). In particular \(x_i=\log_n p_i\) on squarefree n, \(L_k=k/25,\ U_k=16k/5,\ \epsilon_k=e^{-14k}\). Low and high mean the genuine composite sample at orders \(2,\ldots,k+1\) and \(k+2,\ldots,80k\), respectively, with every \(x_i>\epsilon_k\). Fix a positive integer \(\ell<1/(2\alpha)\), and index by all products Q of \(\ell\) distinct primes \(>X^\alpha\) with \(Q<\sqrt X\). At each Q write \(r=1/2-\log_X Q,\ r_0=e^{-U_k}/2,\ v=\log(r/r_0)\); T denotes the selected primes. On n divisible by Q use
\[
 D_Q=\sum_{E\subseteq T^c,\ x_E<1/2-x_T}(-1)^{|E|},\qquad
 P_Q(I)=\sum_{\substack{S\supseteq T,\ x_S<1/2\\w_S\in I}}
                 b(x[S])\mathcal W_{u_S/4}(x[S^c]),
\]
zero elsewhere. In particular only membership of the **core S** matters for \(P_Q\). With \(P_Q=P_Q((L_k,U_k])\), the solution \(Y=1-Y*\kappa\) of L14 §4 extended as zero to the negative half-axis, and \(\sigma=(-1)^\ell\), we have
\[
 \boxed{\displaystyle
 \limsup_X\sum_Q\left|[D_Q]_{\rm low}-\sigma[P_Q]_{\rm high}
             -4Y(v)/(r\phi(Q))\right|\ll_\alpha e^{-k/80}.}               \tag{1}
\]
As always X tends to infinity first. We obtain, for the empty-inclusive low cutoff \(A_\alpha\) and the high cutoff \(P_\alpha\) of L14 (1),
\[
 \limsup_X\left|B_X+[A_\alpha]_{\rm low}-[P_\alpha]_{\rm high}
                      -\omega(1/(2\alpha))/\alpha\right|
                  \ll_\alpha e^{-k/80}.                                \tag{2}
\]
Here \(\omega\) is Buchstab's function. For example \(\alpha=1/(2J),\ J\ge2\) any **fixed** integer, leaves only high cores with at least \(J+1\) entries up to admissible error. Only low composites with more than J small factors can then have price other than the indicator of *no* small factors. There is still no bound on the remaining signed price, and in particular no uniformity claiming that \(J\) can grow arbitrarily with k.

## 2. Mixed unions and the source at a marked simplex

We work first with \(\ell\) positive labels \(x[T]\) each \(\ge\alpha\), total \(1/2-r\), and additional coordinates y of total \(s<r\). Put \(b(\varnothing)=0\) for this note. For \(I\subseteq T\) use \(R=T\setminus I\), and write \(z_B=\sum_{i\in B}x_i\) for any \(B\subseteq T\). For a list z of extra core coordinates of total t, set
\[
 a=a_I(t)=(r+z_R-t)/4,\qquad f_B(w)=(1-(w+z_B)/a)_+ .
\]
The dependence of \(f_B\) on a is understood. For residual list y define
\[
 \mathcal V_{R,a}(y)=
  \sum_{\substack{B,C\subseteq R\\B\cup C=R}}
        (-1)^{|B|+|C|}\Delta_y f_B(0)\Delta_y f_C(0),\qquad
 G_R(a)=
  \sum_{\substack{B,C\subseteq R\\B\cup C=R}}
        (-1)^{|B|+|C|}\frac{(a-\max(z_B,z_C))_+}{a^2}.               \tag{3}
\]
For \(R=\varnothing\) these are \(\mathcal W_a(y)\) and \(1/a\). For nonempty R any nonzero term requires
\[
             z_R<2a,\qquad t<r-z_R,\qquad a>\alpha .                 \tag{4}
\]
In particular the total of **all** marked coordinates plus the extra core is strictly below \(1/2-\alpha\). The case \(r\le\alpha\) has no missed contribution. This also explains why marks in L15's terminal window needed no correcting term.

For a squarefree n containing Q let M be the unmarked list. Define the missing part
\[
 J_Q=\sum_{I\subsetneq T}\sum_{E\subseteq M,\ x_E<r-z_R}
     b(x[I]\oplus x[E])\,\mathcal V_{R,a_I(x_E)}(x[M\setminus E]) ,
\]
where in an actual shape \(r=1/2-x_T\); set it to zero on rows not containing Q. Then exactly, with \(F_T\) as in L14,
\[
  P_Q([0,\infty))+J_Q=\sigma(F_T-D_Q) .                               \tag{5}
\]
Indeed in the union proof of R97ℓ (2), the marked points I of the b-core have been fixed. Each remaining marked point must then be placed on the first leg, the second, or both. These are precisely (3), and all unmarked residual points are handled by the two mixed differences. The same proof on a list of total less than \(1/2\) gives, for \(s<r\),
\[
 \sum_{I\subseteq T}\sum_{E\subseteq[j]}
    b(x[I]\oplus y[E])\,\mathcal V_{R,a_I(y_E)}(y[E^c])
       =\sigma\,\Delta_y\big(4(r-\cdot)^2-1\big)(0),                  \tag{6}
\]
now including \(I=T,E=[j]\) on the left and \(j=0\) as a possible order. One may alternatively apply inclusion-exclusion on the b-recursion over the subsets of T. No arithmetic transition or assumption on primes is used in these two identities.

Write \(d\nu_e(z)=\prod dz_i/z_i\,/e!\) on positive vectors, including a unit mass at the empty vector for \(e=0\), and \(t=\sum z_i\). The following aggregate will occur on **both** sides:
\[
 M(x[T])=\sum_{I\subsetneq T}\sum_{e\ge0}
    \int_{t<r-z_R} b(x[I]\oplus z)\, G_R(a_I(t))\,d\nu_e(z).            \tag{7}
\]

## 3. Absolute estimates, and the true missing price

Here are the needed uniformities. On any fixed cutoff \(c>0\), totals of complete cores at most \(1/2-c\) give
\[
 \sup_{I,\ x_i\ge\alpha}
 \sum_{e\ge0}\rho^e
       \int_{z_I+t\le1/2-c}|b(x[I]\oplus z)|d\nu_e(z)
        \ll_{\alpha,c}1,\qquad \rho=5/4 .                              \tag{8}
\]
We justify the fixed-mark version. The empty I case follows from R97k (8). For all \(c/4\le a\le1/8,\ 0\le B\le1,\ 0<s\le1\), the linear ramp \(f(w)=(1-(B+w)/a)_+\) satisfies
\[
 \sum_{j\ge1}\rho^j\int |\Delta_y f(0)|^2\,d\mu_j^s(y)\ll_c1 .            \tag{9}
\]
For details, if \(A=(a-B)_+>0\) the ramp is \(A/a\) times the usual one of width A. On sum \(s\le A\) only \(j=1\) remains with price \(\rho s/a^2\). For \(s>A\), scale to total one (density factor \(1/s\)). The ramp of width \(A/s\le1/4\) has price \(O_\rho((s/A)^\rho)\) by [R97j §2](../lead/volterra.md), the two-tent estimate immediately after (6). For width \(A/s>1/4\), scale again to width \(1/4\) and total \(s/(4A)\in[1/4,1)\), then use R97j (5). Multiplying by \(A^2/(sa^2)\) bounds both cases because \(\rho<2\). A zero ramp costs nothing. Finite differences in a fixed number of additional marked entries are bounded by summing at most \(2^\ell\) such translates before squaring. Products are bounded by half the sum of the squares. Thus (9) also bounds the sum of absolute integrals for (3) at \(a\ge c/4\); the empty y case is separately bounded.

For (8) induct on \(|I|\), taking absolute values in the original b-recursion. The direct polynomial source is integrable with a uniform bound (the singleton is \(O(z)\) and the pair is \(8zz'\)). Terms with strictly fewer fixed marks in the parent have bounded total by the induction hypothesis, using (9) and the empty-list bound on all remaining coordinates. Terms with all marks in the parent must add a **nonempty** list, with \(\rho\)-weighted absolute density bounded as in (9) for each added total s. The combinatorial choices split the factorials exactly. Hence for partial sums of (8) through any order, as a function \(B(d)\) of the upper bound d for t, the inequality is \(B(d)\le C+C\int_0^d B(v)\,dv\), uniformly; iterate and let the order increase. This proves (8). It implies in particular absolute and uniform convergence of (7), with \(|M|\ll_\alpha1\).

The true missing charge satisfies
\[
 \limsup_X\sum_Q\left|
   [J_Q]_{\rm low^0}-\frac{M((\log_X q)_{q\mid Q})}{\phi(Q)}
                            \right|\ll_\alpha e^{-k/80}.             \tag{10}
\]
Here \({\rm low}^0\) keeps squarefree composite orders \(2,\ldots,k+1\) **without** the least-coordinate cut. Here are details of the transfer.

* For fixed orders \(e,j\) of the extra core z and residual list y, one can exhaust compact positive cuts. Indeed all relevant slacks are \(\gg_\alpha1\). Pairing at each small extra-core coordinate gives a bound for b by a fixed-order constant times its minimum coordinate as in R97ℓ §2; for the complement the same bound follows by pairing in the ramp. This permits absolute exhaustion by the geometric-mean bound on small coordinates and an unmarked large prime as free axis in the cofactor (total \(1/2+r-t>1/2\)). Its two-root price has at most \(O(j^2)\) loss after compact cuts, by R97ℓ (3) with the largest cofactor coordinate free. In the initial small-coordinate bound at fixed orders one can also pay the bounded local factor from all other coordinates, exactly as there. Thus on fixed compact cuts the absolute upper price is at most the reciprocal product integral on the macro labels, z and the slice of y, times \(O(j^2)\). This argument is for an absolute **upper** bound, not an assignment of a main term to an individual order. The order \(j=0\) is impossible on n.
* The smooth cutoff in that bound may be moved between \(\log_n,\log_X\) by uniform continuity, as may the marks, except on vanishing-width strips of zero limiting measure. Using (8) and (9) with \(c=\alpha\), and absorbing \(j^2\) by reducing \(\rho\) to \(6/5\), the sum of those limiting prices for \(e+j+\ell>k+1\) is \(O_\alpha((6/5)^{-k})\). There is no deletion at the moving cutoff on the low side of (10).
* For each fixed e, first cut the additional primes at \(X^\eta\), and group by \(Qd\), where d is their squarefree product disjoint from Q. In the complementary integer \(m=n/(Qd)\) each summand is a product of two ramp differences of widths \((a-z_B)_+,(a-z_C)_+\) and slope \(1/a\). By (4) the combined modulus exponent is at most
\[
    (1/2-r)+t+2a-z_B-z_C\le 1/2-2a\le1/2-2\alpha .
\]
Partition into finitely many fixed boxes of sufficiently small width so that even the three coordinate maxima leave positive slack. [R97m (5)](../lead/moment.md) applies with t there equal to \(Qd\), giving main value \(G_R(a)/\phi(Qd)\) and absolute sum of errors \(o(1)\), since each \(Qd\) has boundedly many decompositions for fixed e. This is the **full** complementary order sum. Changes of base, removal of repetitions, and passage to the truncated complementary orders are justified first at fixed compact cuts and fixed orders. For precision about interchanging limits, [R97m §2](../lead/moment.md) gives a uniform \((5/4)^{\omega(m)}\)-weighted absolute upper price \(O_\alpha(1/\phi(Qd))\) for each such product on the actual sample. Replace the dyad there by \(X/(Qd)\), the shift test by \(Qd\,m+h\), and include the corresponding factor \(1/\phi(Qd)\); the local product on primes of \(Qd\) is \(1+o_\eta(1)\) and the dyad exponent is \(>1/2\). The Fourier tent bounds in that proof are uniform: the width can tend to zero since a tent with width A and height \(A/a\) has transform \(\ll_\alpha(1+|\xi|)^{-2}\). Take absolute values of the product by the two squares. Thus complementary orders may first be truncated at any arbitrarily large fixed integer. At fixed order small complementary primes cost o(1) as their cutoff tends to zero by R97m §2, and repeated large factors are negligible. Intersections with \(Qd\) above the compact cut are negligible by integer counting. Hence the missing orders after comparing with \(k+1\) may use precisely the limiting bound of the preceding bullet. For \(e>k+1-\ell\) on the model side use (8) directly.
* In the last main expression replace the d-sum by its integral in (7) uniformly in the coordinates of Q, as in L15 (4). On the compact support \(a\ge\alpha\), the positive parts are continuous where they start, and at \(t=r-z_R\) every summand vanishes. The e=0 atom is taken exactly. Repetitions in d cost o(1), and the small-coordinate bound and (8) justify exhaustion. Summability in Q follows from \(\sum_Q1/\phi(Q)\ll_\alpha1\). No prime weight has been assigned an unproved shape distribution.


## 4. How the missed charge cancels, including its atom

At fixed macro labels use the original all-marks cumulative
\[
 A(v)=b(x[T])+r\int_0^v\sum_{j\ge1}
     \int b(x[T]\oplus y)d\mu_j^{r(1-e^{-w})}(y)\,dw .
\]
It now depends on all labels, not just r. Apply the reciprocal slices to (6). The fully marked part gives \(A+\kappa*A\) as before; the polynomial source gives \(\sigma(4r^2-1+8r^2v)\). We specify the partly marked part as a measure. For each \(I\subsetneq T\) and extra parent list z of total t in (7), put
\[
 dN_{I,z}(s)=\mathcal V_{R,a}(\varnothing)\delta_t(ds)+
       1_{s>t}\sum_{j\ge1}
             \left(\int\mathcal V_{R,a}(y)d\mu_j^{s-t}(y)\right)ds .
\]
Sum \(b(x[I]\oplus z)d\nu_e(z)\,dN_{I,z}\) over (7) on \(0\le s<r\) to obtain \(dN\). Factorials split exactly by choosing the extra parent positions. Its total variation is bounded uniformly by (8)–(9). Crucially, for \(r-\alpha/2<s<r\) we have
\[
                           dN(s)=M(x[T])\,ds .                         \tag{11}
\]
In fact (4) gives \(r-t>z_R\ge\alpha\) for a contributing term, hence \(s-t\ge(r-t)/2\ge a\). The atom t is outside this range. By the every-slice isometry [R97m (4)](../lead/moment.md), polarized on the two ramps, the sum over positive j at total \(s-t\) is exactly \(G_R(a)\): the integral of the product of derivatives sees both ramps completely. This proves (11), and identifies the **same** G as on the true conditional Gram side. For \(r\le\alpha\), both \(dN\) and M are zero.

Push \(r\,dN(s)/(r-s)\) forward by \(w=\log(r/(r-s))\), and subtract \(rM\,dw\) on the half-line, obtaining a signed measure \(dH_0\). By (11) it is supported on \(0\le w\le\log(1/\alpha)\) and has norm \(O_\alpha(1)\); the possible atom at zero is retained. Equation (6) gives
\[
 A+\kappa*A=\sigma(4r^2-1+8r^2v)-rM v-H_0([0,v]).
\]
Indeed the multiplier \(r/(r-s)\) converts an ordinary density in s into the r-scaled density in the definition of A, retaining its unit factor at the origin. Local integrability for the all-marks part on finite v-intervals follows by (8) with an arbitrarily small fixed positive slack. By the resolvent of L14 (7),
\[
 A(v)=\sigma(4r^2-1)Y(v)+(\sigma8r^2-rM)\int_0^vY(w)dw
                         -\int_{[0,v]}Y(v-w)\,dH_0(w).                \tag{12}
\]
Now take \(v=\log(r/r_0)\). Since \(Y(v)\ll e^{-v/2},\ \int_0^\infty Y=1/4\), for \(r\ge r_0\)
\[
                \frac4r A(v)+M
           =\sigma\left(8r-\frac4rY(v)\right)+O_\alpha(\sqrt{r_0}).   \tag{13}
\]
The missing-source errors use \(r>\alpha\) whenever nonzero; in the remaining terms \(r e^{-v/2}\le\sqrt{r_0}\) even close to \(r_0\). When \(0<r<r_0\), use zero in place of A and \(Y(v)\), and the same estimate holds for large k. A direct replacement of the mixed terms by zero in (5) or (6) would leave an uncontrolled interior M.

## 5. Closing and interpreting the law

Use [L15 (3)](boundary-law.md) **without** the low least-factor cut. Its proof of the comparison for cores fully containing T never needs marks beyond \(1/8\) once the initial restoration of that cut is omitted: all orders at most \(80k\) have multiplicity at most \((80k)^\ell\), the tails at higher orders take the same polynomial loss, and the uniform compact replacement in L15 (4) applies to the actual b on all marked lists. The comparison uses the cumulative A above instead of the closed formula L14 (7). For clarity, on \(r\ge r_0\) the terms of this cumulative are continuous in the ordered macro coordinates on their compact domain at fixed k. Dominated convergence holds for each finite term by the same minimum-coordinate bound, and (8) with \(c=r_0\) gives uniform convergence of their sum. Thus the absolute reciprocal Q-limit of the remaining model tail is valid, just as in L15. This yields the following approximation in summed absolute error \(O_\alpha(e^{-k/80})\) in limsup:
\[
 [P_Q([0,\infty))]_{{\rm low}^0}+[P_Q]_{\rm high}
                    \ \sim\ \frac{4\,1_{r\ge r_0}}{r\phi(Q)} A(v).
\]
The absolute low comparison (2) of L15 for the smooth \(F_T\), and the low tiny-factor bounds for \(F_T,D_T\) in L14, all hold for the present labels: the marked free-axis exponent in those arguments need only have **some** positive lower bound, now \(\alpha\), and the number of other macro factors has a fixed bound. Thus the former terms on the low side of (5) give, in the same norm, \(8r/\phi(Q)\) for \(F_T\) and the retained low bracket for \(D_Q\). Combining (5), (10) and (13) proves (1).

Integration over Q gives L14 (2) for the present cutoffs: the profile \(4Y(v)dr/r\) has unit mass up to exponential error and tests the reciprocal slice at its left endpoint \(t=1/2-\). To replace \(q>X^\alpha\) by \(q>n^\alpha\) in (2), on the actual least-factor cut all orders are fixed, so the width \(O(1/L)\) strips have zero limiting price by compact two-root bounds. Inclusion-exclusion uses only \(\ell<1/(2\alpha)\), summing the finitely many weights as in L14 §2, and gives (2). When \(\alpha=1/(2J)\), a core with \(i\le J\) inside the high annulus must have \(i=J\) and all entries in \([\alpha-u,\alpha]\). Its fixed-order reciprocal slice is \(O_J(u^{J-1})\); R97ℓ (3), (10) bound its total by \(O_J(e^{-(J-1)k/25})\). The statement for low rows follows just by summing over **all** subsets of the small coordinates when their total is below \(1/2\); equality is impossible for squarefree composites.

This removes every **fixed** number of short core orders by imposing a fixed small-label rule. It does not allow sending k to infinity at a prescribed rate in X, suppress the remaining high kernel, or make the large upper-sieve estimates add to a positive lower bound.
