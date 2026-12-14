# R97u · Returning a nested upper proxy through a short-divisor anchor

**Inputs and order of limits.** Use [R97s](hyperbola.md), [R97t](beyond.md) and [LD57 §§1–3](../long-divisors/nested.md), the last as a **one-sided** prime comparison plus full distribution for the larger sequence. These are analytic deductions from the stated distribution inputs, not verification of their proofs in a prover. All limits in X are at fixed positive cutoff parameters, before they can decrease. Keep the same dyad, one fixed \(h=\pm2\), prime output P and \(\langle\, ,\,\rangle,[\,]_P,L,\mathfrak S,H\). Constants in a limsup are uniform in the indicated small cutoffs. No fixed-order estimate is borrowed from a theorem on growing orders.

## 1. What changes in R97t

Put \(Y=X^c,\ \chi=.002\). As there, \(P^-(t)>Y,\ y=\log_Xt,\ v=\max(\{0\}\cup\{\log_Xp:p\mid t,\ p\le X^\chi\})\). Write
\[
 \theta=\tfrac12-y+v/2,\qquad d=\theta-b/2,\qquad b=\log_Xs.
\]
Use \(\theta_+=\max(\theta,0)\), and similarly for d. The empty-record result, including an extension on the other side of the square root, is
\[
 \boxed{\displaystyle
 \limsup_X\frac L{\mathfrak S}
  \sum_{t\le\sqrt X\,Y^\lambda}
   R^{\Omega(t)}e^{\theta_+/c}
   \left|a_{1,t}-\frac{V_1}{\phi(t)}\right|
   \ll_R c^2(1+\lambda)^{R+3}.}                                  \tag{1}
\]
Here \(R\ge1\) is any fixed real **if \(\lambda=0\)**, and \(R=1\) if \(\lambda>0\); \(0<c,\ c(1+\lambda)\le a/32\) for a sufficiently small absolute a. The order in the weight is that of t. Also:
* R97t (5),(7),(8) hold with \(\nu=2\), in (5) with the restriction just stated. In particular any signs on actual least primes in \((X^{c_0},X^{d_0}]\) cost \(O(d_0^2)\) in (8), independently of \(0<c_0<d_0\).
* R97t (1) holds with \(\nu=2\) **on taking the positive part in place of the absolute value**, for its entire coefficient class and with arbitrary fixed \(R\ge1\) also on its longer side. It holds with absolute values on classes \(d\ge32c\). A two-sided aggregate bound allowing full unweighted small-part records, as well as selected records, is given in §5 below. We do not claim a general two-sided version of R97t (2) with exponent two.

### A nested transfer principle

For \(0<\Delta\le\Delta_0\) choose \(\Delta_0\) small enough for LD57. Denote its sequences by \(F_\Delta\), \(C_\Delta(X)=\frac L X\sum_{m\sim X}F_\Delta(m)\). They satisfy
\[
  P\le F_{\Delta'}\le F_\Delta \quad(0<\Delta'\le\Delta),\qquad
  C_\Delta(X)=1+O(\Delta^2)+o_{X;\Delta}(1),
\]
\[
  \langle W,F_\Delta\rangle=C_\Delta(X)M(W)+O_A(L^{-A})
\]
for odd-modulus divisor packets of support \(X^{.5+\Delta}\) with divisor-power bounded coefficients, including signed packets. Set \(a=\min(10^{-4},\Delta_0/4)\). Only the last relation is used with signed coefficients. An extra common fixed power of L can be divided out first. Errors with arbitrary log savings may depend on all fixed parameters, including widths.

Consider the rows \(st\mid n\) of R97t §2, with \(I=1_{P^-(n/(st))>Y}\), and the polynomials \(U_m,V'_m\) on that quotient. Write \(\mathcal E\) for the independent model conditional on this row, with probabilities \(\phi(s)/\phi(sp)\) at odd primes \(p\le Y\); thus \(\mathcal E I=V_s\). Allow a nonnegative target \(Z\) with two approximants \(L_m\le Z\le H_m\) on these integers **and in this model**, satisfying
\[
 H_m-L_m=V'_m,\qquad \mathcal E V'_m\le B_m V_s,\quad
 B_m\le(C/m)^{2m}.
\]
These are polynomials like \(U_m\) as regards their support and divisor multiplicities. For any nondecreasing widths \(\Delta_m\) sufficient at stage m, put \(F_m=F_{\Delta_m}\). Then for \(m_0\le m\le N\)
\[
                ZP\le H_N F_N-\sum_{m=m_0}^{N-1}L_m(F_{m+1}-F_m).
                                                                    \tag{2}
\]
This follows by bounding \(ZF_{m_0}\) and needs **no monotonicity of the approximants**. Multiply by the row indicator. In a class with these same widths and indices, sum with any allowed nonnegative weights. The main term on the right is the sum, with these weights and factor \(1/\phi(st)\), of
\[
 C_{m_0}\mathcal E Z+C_N\mathcal E(H_N-Z)
     +\sum_{m=m_0}^{N-1}(C_{m+1}-C_m)\mathcal E(Z-L_m).
\]
Here \(C_m=C_{\Delta_m}(X)\). Each \(L_m\) is evaluated at both widths: never use distribution at the narrower width for the larger packet. Thus an upper error budget before the row factor is
\[
       O\left(\Delta_{m_0}^2\,\mathcal E Z+
       \left[B_N+\sum_{m=m_0}^{N-1}\Delta_{m+1}^2 B_m\right]V_s
          \right)+o_X(V_s),                                        \tag{3}
\]
apart from the aggregate log error. One can select the rows with positive discrepancy first, so this is a budget for their positive parts. In particular no factor counting the number of rows multiplies the log error.

## 2. Upper estimates and both signs away from the edge

Use \(l=\lfloor d_+/c\rfloor,\ i=\lfloor b/c\rfloor,\ N=\lfloor a/(16c)\rfloor,\ \Delta_m=(i+1)c/2+\lceil\lambda\rceil c+(4m+6)c\), as in R97t. First \(b\le a\), so \(\Delta_m\le3a\). For \(l<32\), (2) with \(m_0=1,\ Z=I,\ H_m=U_m,\ L_m=U_m-V'_m\) gives the required upper budget, since \(B_N\) is superpolynomially small. For the other bands put \(m_0=\min(N,\lfloor l/16\rfloor)\), and apply (2) twice:
\[
\begin{array}{c|cc}
 Z & H_m& L_m\\ \hline
 U_{m_0}-I & U_{m_0}-U_m+V'_m & U_{m_0}-U_m\\
 I-U_{m_0}+V'_{m_0} & U_m-U_{m_0}+V'_{m_0}&U_m-U_{m_0}+V'_{m_0}-V'_m .
\end{array}
\]
Both Z are nonnegative and cost at most \(B_{m_0}V_s\) in expectation. Adding back the base polynomial in each row uses the Maynard calculation in R97t §2 with no wall fee. This gives both signs with the same factorial localization. When \(b>a\), both signs follow as in R97t using the crude bound for small l and the base estimate otherwise; powers of \(1/a\) are absolute constants. In all cases the row class weights, cutoffs on \(g_s\), support, counting the splittings of \(stj\), and summability over i,l,m are exactly those checked in R97t §2, using \(\nu=2\) in the cost calculation only. In particular \(B_Ne^{1/c}c^{-R}=O_{R,A,a}(c^A)\). This proves the positive-part assertion, and the two-sided assertion off the edge.

We will also use an elementary variant of the first row of this argument. Let \(T\) be a set of odd base moduli \(t\le X^{.5}\), and in each row take a cutoff \(Z_t\in[X^D,X^{2D}]\), \(0<2D\le a/32\), strictly below \(P^-(t)\). Write
\[
 V(Z)=\prod_{2<q\le Z}(1-1/(q-1))
\]
over primes. In addition to the empty event \(E_t(Z_t):t\mid n,\ P^-(n/t)>Z_t\), consider
\[
           A_{t,p}: \quad t\mid n,\qquad P^-(n/t)=p
\]
for \(X^D<p\le Z_t\). **This allows \(p^2\mid n/t\)**. For arbitrary subsets and nonnegative weights \(w_t\ll_D1\), write \(\mu_t=1/\phi(t)\), \(A^0_{t,p}=\mu_tV(p^-)/(p-1)\), where \(V(p^-)\) excludes p. Uniformly in these selections,
\[
\begin{split}
 \sum_{t\in T} w_t\Big[
  \big(\langle 1_{E_t(Z_t)},P\rangle-\mu_tV(Z_t)\big)_+
   +\sum_{X^D<p\le Z_t}
             \big(\langle 1_{A_{t,p}},P\rangle-A^0_{t,p}\big)_+
 \Big]\ll \frac D L\sum_{t\in T}w_t\mu_t+O_{A,D}(L^{-A}).          \tag{4}
\end{split}
\]
Indeed use (3) for \(Z=I,\ m_0=1\) on the base t or tp, respectively; in the latter case sieve the quotient by primes **strictly less than p**. Use \(N=\lfloor a/(32D)\rfloor\) and widths \((4m+7)2D\), allowing for p in the modulus. With these moving cutoffs the prime blocks use the actual endpoint, omitting p itself in the strict case; the factorial bound is uniform. For each combined modulus \(tpj\), choose p among its prime factors and split t and j at p; hence a divisor-power multiplicity. On the empty rows \(tj\), splitting a divisor suffices. The width and terminal costs in (3) give \(O(D^2)\) relative to the model. Finally \(V(X^D)\ll1/(DL)\) for X sufficiently large, and all minimum events together have model at most \(\mu_t V(X^D)\) by telescoping. Constants in the first term of (4) do not grow with the bound on the weights. The proof still works for arbitrary subsets of the band independent of how \(Z_t\) is specified, provided all the primes used are below \(P^-(t)\).

## 3. Recovering the missing sign through the least failed test

Let \(\sum_T w_t/\phi(t)\) be bounded at fixed D, and let its part with \(X^{.5-\eta}<t\le\sqrt X\) tend to zero as \(\eta\downarrow0\), in limsup in X. Then (4) holds in **both directions simultaneously**, with \(O_{A,D}(L^{-A})\) replaced by \(o_{X;D}(1/L)\). Only limsup is intended: after multiplying by L the limsup of the excess over the asserted bound is zero. To prove this first restrict to \(t\le X^{.5-\eta}\). Fix \(\sigma=D/2^J\) for an integer J sufficiently large in terms of \(\eta,D\).

* On requiring \(E_t(X^\sigma)\), use the upper and lower \(U_M,U_M-V'_M\), \(M=\lfloor\eta/(16\sigma)\rfloor\). Their combined moduli \(tj\) are \(\le X^{.5-\eta/2}\) for \(\sigma\le\eta/32\). Ordinary maximal-endpoint Bombieri–Vinogradov suffices at fixed h. Multiplicities are bounded by a fixed divisor power (or recover t by its factors above \(X^\sigma\)), and the two endpoints may be moved by h. As in R97s the replacement of the total prime count by \(X/L\) only gives a relative \(O(1/L)\) on the model. The absolute discrepancies summed with the given weights cost in limsup after multiplication by L at most
\[
               O(B_M/\sigma)\limsup_X\sum_T w_t/\phi(t).
\]
* The event just evaluated is the disjoint union of \(E_t(Z_t)\) and the events \(A_{t,p}\) for \(X^\sigma<p\le Z_t\). The **same exact union law** holds for their model values. For each t the sum of the absolute discrepancies is at most twice the sum of the positive parts plus the absolute discrepancy of the union. To pay the positive parts use (4) at D and at \(D/2,\ldots,\sigma\) with the upper endpoint of each additional band. The additional cost is geometric, \(O(D/L)\) times the original base mass, not \(O(D^2/(\sigma L))\).
* Take X to infinity, then J to infinity so \(B_M/\sigma\to0\). Finally return the deleted t strip and let \(\eta\downarrow0\): negative deficits there are bounded by model values, at most \(O(1/(DL))\) per unit base mass, and positive excesses are paid by (4). This proves the assertion, with an absolute first constant.

For the strip condition in our applications it suffices to leave one prime of a rough t free, bounded below by \(X^D\) with D fixed, and apply Mertens over the exponent interval of width \(\eta\) at fixed remaining factors. At this final strip removal alone losses depending on D and the bound on the weights are harmless. The use of the base t with a still **short** modulus, before introducing p or enforcing the full rough cutoff, is essential to this argument.

For (1) at \(\lambda=0\), only \(l<32\) remains. Use \(D=c,\ Z_t=X^c,\ w_t=R^{\Omega(t)}\) on these rows. Here \(\theta<32c\) so the exponential is bounded, and (3) of R97t gives \(\sum w_t/\phi(t)\ll_R c\). The preceding result supplies the desired \(O_R(c^2)\) on the H scale. In particular the gain does not require an extra slowly growing cutoff measuring how many terms of the upper polynomials are used.

For (9) of R97t split into the bands indicated there, and use \(l=\lfloor d_+/(2D)\rfloor\), \(d=(1-x)/2-y+v/2\), \(x=\log_Xp\in(D,2D]\). All \(l\ge32\) are already handled by the two-sign correction in §2 with \(s=p\), moving Y as in that proof. At \(l<32\) we have
\[
  X^{.5-2D}<t\le\sqrt X,\qquad P^-(t)>X^D,\qquad v\le130D.
\]
The harmonic mass of these t is \(O(D)\): use (3) of R97t with empty record at c=D since \(\theta\le67D\). For each t admit all primes up to \(Z_t=\min(X^{2D},P^-(t)-1)\), or \(Z_t=X^D\) if this leaves none above \(X^D\). They are strictly below \(P^-(t)\). Thus the union step can use all the primes it needs; subsequent restriction to the required \((p,t)\) cells only decreases an absolute sum. The two-sided (4) now gives \(O(D^2)\) on the H scale. To pass to (9), one may delete \(p^2\mid n\) since the total number of such n is \(O(X^{1-D})\), with at most \(X^{o(1)}\) labels per n. Multiplying \(A^0_{t,p}\) by \(1-1/p\) costs \(o_D(1/L)\) in the absolute sum and gives exactly the \(V_{p,p}\) model there. R97t §4 now applies with exponent two. In particular
\[
 \limsup_X\sum_{X^{c_0}<p\le X^{d_0}}
             \big|[1_{P^-(n)=p}A(n)]_P\big|\ll d_0^2 .             \tag{5}
\]
The gain controls a genuine signed quantity at each first label after taking absolute values between labels. It is not a bound for a fixed number of further factors.

## 4. The long side and special values

For \(R=1\), first remove the exponential weight on \(\sqrt X<t\le\sqrt X\,Y^\lambda\). The weighted estimate for the part \(l\ge32\) is already two-sided, so it suffices to bound the **whole** long-side discrepancy in absolute sum without the exponential. Its positive parts have been bounded. The unweighted total on actual \(Y\)-rough n is that on the complementary interval
\[
                       \sqrt X/Y^\lambda\le k<\sqrt X
\]
up to endpoint factors between 1 and 2, by \(k=n/t\). Such endpoint differences cost \(o_{X;c,\lambda}(1)\) on the H scale by R97s (2), leaving a prime free in a vanishing-width rough interval. The short side has just been proved, including arbitrary restrictions. The two model sums differ after H normalization by
\[
 \frac{e^{-\gamma}}c\big(J_1(U+\lambda)-2J_1(U)+J_1(U-\lambda)\big)
       +o_{X;c,\lambda}(1),\qquad U=1/(2c).
\]
As \(U-\lambda\gg1/c\), (6) of R97t at 1 makes this \(O_N(c^N)+o_X(1)\) for each fixed N: the asymptote is linear. This gives (1) by the positive-parts identity, restoring the bounded exponential on \(l<32\). A weight on the **order** of t would not be carried to the same weight on k. We have not used this shortcut for \(R>1\).

Thus (5) of R97t on \(|z|\le1\) gives an **absolute** error \(o(1)\) even with upper cutoff \(X^{1/2+c^{1/2+\epsilon}}\), \(0<\epsilon<1/2\) fixed, taking \(\lambda=c^{-1/2+\epsilon}\). For \(\lambda=0\) we have every fixed complex disc. In particular, suppressing terms tending to zero as X grows at fixed c and using \(F_X\) of R97t, we have
\[
 \begin{split}
 F_X(-m;c,0)&=O_m(c^2)\qquad(m=1,2,\ldots),\\
 \partial_z F_X(-1;c,0)&=2+4c+O(c^2),\\
 \partial_z^2 F_X(-1;c,0)&=4\log U+8c(\log U-2)+O(c^2\log U),\\
 [1_{P^-(n)>Y}\tau(n)]_P&=e^{-2\gamma}(c^{-2}+2c^{-1})+O(c^2),\\
 \limsup_X |B_X+J_c(X)|&\ll c^2 .
 \end{split}
\]
For the derivatives use \(a_0(-1+w)=e^\gamma(w+O(w^3))\), \(a_1=z^2a_0\) and differentiate the terms through degree 4 in the expansion of R97t; the remainder on the disc of radius \(1/2\) is small enough by Cauchy. The last line retains only the **same** unexplained odd-composite term. The estimates neither prove a negative sign there nor put \(c=0\) at any finite X.

## 5. Full records, with a possible initial forbidden band

There is also a joint two-sided version for *all* small-part records. Fix \(R\ge1,\ M>0,\ 0<\rho_0<1\). Take either \(\sigma=0\) or \(\rho_0 c\le\sigma\le c\). Consider every odd s with
\[
 X^\sigma<P^-(s),\quad P^+(s)\le Y,\quad b=\log_Xs\le\xi=1/24
\]
(including 1) and all \(P^-(t)>Y,\ t\le\sqrt X\). Here there is **no** additional cutoff \(\sqrt{X/s}\). Then
\[
 \boxed{\displaystyle
 \limsup_X \frac{1}{V(X^\sigma)}
  \sum_{s,t}R^{\Omega(t)}e^{M\theta/c}
    \left|a_{s,t}-\frac{\pi(s)}{\phi(t)}\right|\ll_{R,M,\rho_0} c^3 .} \tag{6}
\]
At \(\sigma=0\), \(V(1)=1\); at \(\sigma=c\), this reproves the short side of (1) since \(LV_1/\mathfrak S\sim e^{-\gamma}/c\). On the smaller domain \(t\le\sqrt{X/s}\), also insert \(e^{M b/c}\) by increasing M, since \(b\le2\theta\). In particular one may take arbitrary phases depending jointly on the *entire* small-prime-power factor s and the short rough divisor t. The normalizing denominator does not shrink when a rare subfamily is selected.

Here are details to prevent spurious losses of a log or a c at very long records.

**Positive parts.** First consider the same positive-part sum with \(e^{M(\theta+b)/c}\) and \(b\le\xi\). For \(b\le a\) the width in §2 can be replaced by \((i+1)c+(4m+6)c\), since \(y\le.5\). For \(l\ge32\) the Maynard base still works, since \(r\ge-v/2\ge-.001,\ z=\log_X j\le a/2\); the three left sides in R97s §2 are still at most \(1-32c,<3.88,<9.97\), respectively. For \(b>a,\ l<32\) use R97s (2) and \(1\ll_a(b+c)^2\), since \(st\le X^{.5+\xi}\). The harmonic bound for t at fixed s becomes
\[
       \sum_{d_+<(l+1)c}\frac{R^{\Omega(t)}}{\phi(t)}
             \ll_R c(1+l+b/c)^{R+1};
\]
indeed \(\theta<(l+1)c+b/2\), so apply R97t (3) with the empty record and round up the band. Since \(\theta=d+b/2\), the exponential costs at most \(e^{M(l+1)}e^{3Mb/(2c)}\). The first is summable against the factorial estimates, including the capped term: \(B_Ne^{A/c}=O_{A,B}(c^B)\) for any fixed A,B. Thus the sum of positive parts is bounded by
\[
  \ll_{R,M} c^3\sum_s\pi(s)e^{3Mb/(2c)}(1+b/c)^{R+3}
         +o_{X;c}(V(X^\sigma)).
\]
The same calculation bounds **both** parts when \(l\ge32\). For any fixed \(A>0\),
\[
      \sum_{s:P^-(s)>X^\sigma}\pi(s)e^{A b/c}\ll_A V(X^\sigma)
\]
over all odd Y-smooth s, by independence in the model and
\(\sum_{p\le Y}(p^{A/\log Y}-1)/p=O_A(1)\), with uniformly bounded higher local tails for large X. This proves the desired estimate on the positive parts, with any fixed exponent M.

**Tail beyond \(\xi\).** For every fixed \(A>0\), uniformly in the allowed t,
\[
 \left\langle 1_{t\mid n,\,P^-(n)>X^\sigma,\,S(n)>X^\xi},P\right\rangle
       \ll_{A,\rho_0} e^{-A/c}\frac{V(X^\sigma)}{\phi(t)} .        \tag{7}
\]
If \(\sigma>0\), take a subproduct d of the smooth part, crossing \(X^{\xi-c}\) but at most \(X^\xi\). It has all factors in \((X^\sigma,Y]\), and \(dt\le X^{.56}\). Apply R97s (2) to the empty record at \(\sigma\), with rough divisor dt. Sum \(1/\phi(d)\) after tilting by \(d^{B/(cL)}\), with B sufficiently large. The Euler product is bounded in terms of \(B,\rho_0\) by Mertens, and \((d,t)=1\).

For \(\sigma=0\) take the first \(u=c/2^j,\ j\ge1\), at which the full part \(s'=S_{X^u}(n)\) composed of primes up to \(X^u\) is at most \(X^\xi\). Thus \(X^{2u}\ge3\). If \(s'>X^{\xi/2}\), use R97s (2) for \((s',t)\) at u and the tail of the independent model there. Otherwise there are more than \(\xi/(4u)\) prime factors with multiplicity in \((X^u,X^{2u}]\); choose a subproduct e of exactly \(\lfloor\xi/(5u)\rfloor\) of them. Use R97s (2) for \((s',et)\) at u, since \(s'et\le X^{.5+\xi/2+2\xi/5}\) and \((e,t)=1\). Summing over \(s'\) costs at most 1 on this second branch. The R97s crude bound is uniform down to \(uL\ge\log\sqrt3\) by its proof, including when the smaller prime table is empty.

For \(uL\ge \sqrt L\) tilt the first-branch model by \(s'^{B/(uL)}\), and the second sum over e by \(e^{B/(uL)}\) (a power of the integer e). The latter Euler product is over one block only. Both cost \(O_B(1)\) and give any fixed exponential rate in \(1/u\) by increasing B. For \(uL<\sqrt L\) use the same powers with \(B=1/10\); since \(uL\ge\log\sqrt3\) and all primes are odd, both local series stay geometric and the cost is still bounded. A fixed positive rate now yields \(O(e^{-c_1\sqrt L})\) after summing these dyads. Summing the first set geometrically proves (7) at large X. The model tail follows directly from the preceding exponential moment bound.

**Recovering deficits.** At fixed t, before any upper bound on s, the record events partition \(t\mid n,\ P^-(n)>X^\sigma\), whose model is \(V(X^\sigma)/\phi(t)\). At \(\sigma>0\) this event is handled by (1) at \(\lambda=0,\ c'=\sigma\), restricted to \(P^-(t)>Y\). The short-side proof of (1) above works with \(e^{K\theta/c'}\) for any fixed K: the small-l band is bounded, and the other bands use a factorial. At \(\sigma=0\) the base event is just \(t\mid n\). Its discrepancy with these weights is \(o_{X;c}(1)\): apply LD56 (1) at an arbitrarily small fixed width to the signs with majorant the unsigned sum; the model mass is bounded at fixed c (by Mertens), then let the width decrease. This argument requires no \(o(1/L)\) saving in that case.

At fixed t bound the full sum of absolute discrepancies by twice the positive parts plus the absolute discrepancy of the base. Use the weight \(R^{\Omega(t)}e^{M\theta/c}\) on all those rows; unlike at the positive-part step, it cannot depend on s. The omitted long-record positive parts in the full sum are bounded by (7), since \(\theta<1,\ \sum_t R^{\Omega(t)}/\phi(t)\ll_R c^{-R}\); take \(A>M+1\). Finally restrict to the stated records. This proves (6). In particular, the postselected record statement does not require imposing or conditioning on a complete nonempty factorization of the rest of n.

### Finite audit

[The paired audit](beyond97.py) checks (2) for the three choices of Z above on finite count grids, including nonmonotonic upper polynomials, the Maynard slot arithmetic and the independently expanded model recurrence, and the complementary short/long and least-factor identities on a toy rough cutoff at both actual shifts. It cannot test the external distribution inputs or the limiting assertions.
