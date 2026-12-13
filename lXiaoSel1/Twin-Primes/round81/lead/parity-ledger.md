# R81 · A nonnegative parity obstruction for the one-sided ledger

**Scope.** This tests a deduction from the *outputs* of one-sided sieve transfer. It is not a model of consecutive integers satisfying all arithmetic or Fourier constraints, and not an impossibility theorem for twin primes. The following proof gives a witness at the level of the factor-list brackets, including signed composite inputs. It is stronger at that level than assigning unrelated values to the separate triangle bounds.

Use [the oriented notation](bridge.md), \(m=m_X\), \(\widetilde m(F)=m(\lambda F)\), and \(I=1_{P^->y},\ y=X^\eta\). As in [R79](../../round79/lead/calibrated.md) and [R80](../../round80/lead/unweighted.md), first send X to infinity at fixed auxiliary choices, then decrease \(\eta\). All labels here are restricted to the rough dyad. Give every two independent **actual one-end lists** (one at n, one at r in the dyad) mass
\[
          \frac{1-\lambda(n)\lambda(r)}{M^2}.
\]
This is nonnegative, not a probability law. Its bilinear table is
\[
 {\cal B}(F,G)=m(F)m(G)-\widetilde m(F)\widetilde m(G).                \tag{1}
\]
A translated dyad changes fixed bounded test entries negligibly. Even requiring coprime lists costs \(O_\eta(\log^2 X/y)\) per bounded entry, by summing over a shared prime. We impose no matching of r to the integer \(n+2\). All within-list identities, ordinary masses and order or dominance comparisons are genuine. A positive same-parity pair has *zero* weight. In particular \({\cal B}(P,P)=0\).

## 1. Uniform invisibility to one-sided small-divisor tests

Fix any \(D_0<1\), and let the modulus-side column have the form
\[
 U(n)=I(n)\sum_{\substack{d\mid n\\d\le X^{D_0}\\P^-(d)>y}}a_d,\qquad
 \sum_d |a_d|/d \ll \eta^{-C}
\]
with 1 allowed and coefficients possibly signed. Constants can depend on the fixed margins and meshes. For any true-list input A supported on I with \(\limsup_X m(|A|)\ll\eta^{-C}\) one has **in both orders**, for every fixed \(N>0\),
\[
 \limsup_{X\to\infty}|{\cal B}(A,U)-m(A)m(U)|=o_{\eta\downarrow0}(\eta^N).
                                                                    \tag{2}
\]
The same holds for any fixed-size linear combination with polynomially growing coefficients. This is a statement about first moments, not a discrepancy theorem on actual primes.

Here is a proof. Rescale the ordinary [R78 §2](../../round78/lead/transfer.md) mass recursion to a least exponent 1:
\[
 T_1(v)=1_{v\ge1},\qquad T_{j+1}(v)=\int_1^{v-1} T_j(w)\frac{dw}{w}
\]
with empty integrals zero. For \(T=X/d,\ v=\log T/\log y>1\), the ordinary j-factor count in \(T<r\le2T,\ P^-(r)>y\), normalized by \(T/\log T\), tends to \(T_j(v)\) up to \(o_\eta(1)\) uniformly in this range of d. Indeed for fixed v this follows by integrating the last prime by PNT as in R78, with powers negligible. On the compact interval \([(1-D_0)/\eta,1/\eta]\) at sufficiently small fixed \(\eta\), each limit is continuous and only finitely many j occur. Squeeze the rough cutoff between \(T^{1/v_i}\) at adjacent points of a fixed fine mesh, for each unsigned count separately. Sending the mesh width to zero gives the uniform assertion since \(T\ge X^{1-D_0}\).

The ordinary alternating density \(R(v)=\sum_{j\ge1}(-1)^{j-1}T_j(v)\) equals 1 on \([1,2]\) and \(R'(v)=-R(v-1)/(v-1)\) for \(v>2\). Hence \(R(v)=\rho(v-1)\) with \(\rho=1\) on \([0,1]\) and \(u\rho'(u)=-\rho(u-1)\) above 1. Integrating gives \(u\rho(u)=\int_{u-1}^u\rho(t)dt\) for \(u\ge1\). A first zero is impossible, so \(\rho\) decreases weakly and \(\rho(u)\le1/\lfloor u\rfloor!\) by iteration. Thus the **signed** rough density with sign \((-1)^j\) is \(-\rho(v-1)\). Complete multiplicativity allows common factors of d and r. Factoring out each d yields
\[
 |\widetilde m(U)|\le
  \frac{\sum |a_d|/d}{1-D_0}
  \{\rho((1-D_0)/\eta-1)+o_\eta(1)\},
\]
where the little-oh inside braces is as X tends to infinity at fixed \(\eta\). This proves (2). Also the unsigned sum of the \(T_j\) at v is at most v, by the same integral recursion or induction in unit intervals. Consequently such a U itself is an allowed signed A with one extra power of \(1/\eta\) in the estimate for \(m(|A|)\).

In particular the exact-I expansions in R79 and R80, including the clipped upper, meet these requirements. One may take \(D_0=.63\) to absorb the fixed-cell dyadic margins through \(5/8\). Each selected squarefree divisor has its descending order fixed, or a bounded number of marked representations; even a fixed polynomial loss in \(1/\eta\) would do. Mertens gives \(\prod_{y<p\le X}(1+1/p)\ll1/\eta\). The two ingredients still hold after the X-dependent convex calibration of R79. The estimate is more accurate than any power of \(\eta\) **after** taking the X limit; it is not an assertion of zero defect at every fixed \(\eta\). It applies to the actual common multipliers \(m(U)\), including all negative terms, not just to the inequalities on the terminal costs. In particular comparing two transferred columns or retaining the fixed sign of an indicator does not on its own break this witness.

## 2. Direct checks and the size of the failure

Write \(m_t=\lim m(Y_t)\), \(\rho_t=\rho(1/t-1)\). The table gives
\[
 {\cal B}(P,Y_t)\longrightarrow m_t-\rho_t,\qquad
 {\cal B}(Y_t1_{\Omega=j},Y_t)\longrightarrow T_j(1/t)(m_t+(-1)^j\rho_t).
\]
These formulas also check the relevant unpriced signs of the R76–80 ledgers, without fitting any independent free parameters.

* At .265 put \(f=\log(147/53),\ g=T_3(1/.265)<.09751\). Then \(T^*=2f,\ U^*=2fg,\ J^*=2f(1+2g)\) meet the three input inequalities in [R76 §1](../../round76/lead/signed.md). The six-entry signed identities continue to hold.
* At .2 one has \(T^*=2(m_2+m_4)>2\log4,\ m_t+\rho_t\le 2.808+1/24<K\), with \(m_j=T_j(5)\) and K as in [the axis bound](bridge.md). Triple versus prime there costs zero, four-prime versus prime costs \(2m_4\); thus even the improved R81 prices admit this table. At .170 the corresponding \(m_t+\rho_t<3.303+1/24<3.4744\) by R78 and \(\rho_t\le1/24\); the prime-row lower bound holds already by \(m_t\ge 1+\log(.83/.17)+T_3(1/.17)\), with \(T_3(1/.17)>.64\) by the same integral. With the R78 reference rate left at its separate value \(\delta_0(1+o(1))\), the distinguishing hypothesis is **not** among the inputs.
* For the R79 calibrated W, \({\cal B}(W,P),{\cal B}(W,W)\to1\) in the auxiliary limits by (2), so \({\cal B}(W-P,W-P)\to-1\). At the R80 cut .161, \(C=Y_{.161}-P,\ c=\lim m(C)\). The R80 mixed table is respected by (2), and
\[
 \lim {\cal B}(C,C)/c^2=1-(1-\rho_{.161})^2/c^2\in(.838,.853)
\]
using \(2.48730<c<2.487351,\ 0\le\rho_{.161}\le1/120\). This passes the actual bounds and misses the sufficient .8783.

Finally (1) paired with a prime doubles every even-order row and kills every odd-order row. Thus on the **precise** signed Chen band, without an asymptotic sign heuristic,
\[
 B^*=0,\qquad A_X^*=D_X^*\ \longrightarrow\
     \log(.839/.161)+\log(.54/.46)>1.81114899 .
\]
The required upper test is about .50334. In fact **no deduction using only the indicated first-moment rules with arbitrarily small auxiliary errors, the quoted inequalities, and nonnegative factor-list pairing algebra** can force a universal upper limit below 1.81114899 on this D. That number is a lower limit on the ceiling of this restricted proof method, not a lower bound on the real D. In particular very small transfers on both orientations, or availability of the correct normalized first moment for every one-sided modulus, do not justify treating \(W_+\) as such a modulus. A proof needs further information that excludes (1), e.g. an arithmetic signed estimate that couples the two complete factor lists at the specified shift.
