# R97-L14 · A boundary operator for one, two or three true macro-prime labels

Fix \(h=+2\) or \(-2\) separately. Use exactly [R97ℓ](../lead/annulus.md), its \(b,\mathcal W,\mathcal P,A\), and
\[
 [f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n),\quad H=\mathfrak S_2X/\log^2 X,\quad
 \mathfrak S_2=2\prod_{p>2\ \mathrm{prime}}(1-(p-1)^{-2}),\quad B_X=[1_{\mathbb P}].
\]
For large integer k put \(L_k=k/25,\ U_k=16k/5,\ \epsilon_k=e^{-14k}\). The following low and high brackets are **both** restricted to squarefree composites, \(x_i=\log_n p_i>\epsilon_k\) for every prime factor of n. The low bracket has \(2\le\Omega(n)\le k+1\); the high bracket has \(k+2\le\Omega(n)\le80k\). Use \(x_S=\sum_{i\in S}x_i,\ u_S=1/2-x_S,\ w_S=\log(1/(2u_S))\), \(x[S]=(x_i)_{i\in S}\).

## 1. Statement and the new support

For fixed \(1/8\le\alpha<1/2\), let
\[
 A_\alpha(x)=\sum_{\substack{x_S<1/2\\ x_i\le\alpha\;(i\in S)}}(-1)^{|S|},\qquad
 P_\alpha(x)=\sum_{\substack{S\ne\varnothing,\ x_S<1/2,\ w_S\in(L_k,U_k]\\
                      x_i\le\alpha\;(i\in S)}}
                b(x[S])\mathcal W_{u_S/4}(x[S^c]).
\]
The empty term in A is 1. Then
\[
 \boxed{\displaystyle
  \limsup_X \left|B_X+[A_\alpha]_{\rm low}-[P_\alpha]_{\rm high}
             -\frac{\omega(1/(2\alpha))}{\alpha}\right|\ll_\alpha e^{-k/80}.}       \tag{1}
\]
Here \(\omega\) is Buchstab's function. This is a finite-shape alternative to R97ℓ, **not** a positive lower bound: the left side contains a new signed composite statistic, not the old one with a free positive constant.

For example, \(\alpha=1/4\) gives 2. On every low row with at least two prime factors \(>n^{1/4}\), all smaller factors together have product \(<\sqrt n\), so the price is 1 if **none** are present and 0 otherwise. At \(\alpha=1/8\), if at most four factors are \(\le n^{1/8}\), the same 1-or-0 rule holds (equality at the middle has zero occurrence for squarefree n). On the high side the portion with \(|S|\le4\) at \(\alpha=1/8\) is negligible at the stated precision, as verified in §5. This excludes **four small factors in the core**, not four factors of the full integer. In particular the low sample in (1) includes semiprimes where both primes exceed the threshold. For \(\alpha=.48\) the constant is also 2, not the under-1 interior price of [L13](relative-front.md): the absolute window now includes the whole moving endpoint.

## 2. The weighted identity giving (1)

Fix \(l=1,2,3\). Give each unordered l-subset T with \(x_i>\alpha\) for \(i\in T,\ x_T<1/2\) a bounded symmetric Lipschitz weight \(\psi(x[T])\) on \([\alpha,1/2]^l\). Write \(r=1/2-x_T>0\), and
\[
 \begin{split}
 D_T(x)&=\sum_{E\subseteq T^c,\ x_E<r}(-1)^{|E|},
 &F_T(x)&=\sum_{E\subseteq T^c}(-1)^{|E|}4(r-x_E)_+^2,\\
 P_T(I;x)&=\sum_{\substack{S\supseteq T,\ x_S<1/2\\ w_S\in I}}
               b(x[S])\mathcal W_{u_S/4}(x[S^c]).
 \end{split}
\]
A sum over T below always includes this eligibility condition. Define \(f_l(t)\) by integrating \(\psi\) on the reciprocal slice \(\sum y_i=t,\ y_i>\alpha\), measure \(d\mu_l^t=(l!\prod_i y_i)^{-1}\prod_{i<l}dy_i\), with the last coordinate eliminated. Take its **left limit** at \(t=1/2\); \(f_1(t)=1_{t>\alpha}\psi(t)/t\) on the relevant range. Then
\[
 \boxed{\displaystyle
 \limsup_X\left|
 \left[\sum_T\psi(x[T])D_T\right]_{\rm low}
 -(-1)^l\left[\sum_T\psi(x[T])P_T((L_k,U_k];x)\right]_{\rm high}
 - f_l(1/2)\right|\ll_{\alpha,\psi}e^{-k/80}.}                          \tag{2}
\]
A useful orientation check: one mark q gives \(D_q+P_q^{\rm high}\) in this notation, with the plus sign on the **unsigned convention for P** (P itself may be negative). On the low squarefree sample \(n=qm\),
\[
 D_q=\sum_{e\mid m,\ e<\sqrt n/q}\mu(e),\qquad
             A+D_q=-\mu(m)D_q .
\]
Indeed split A at q and complement the q-free divisors in m. If the only two eligible singletons q and \(q'\) have \(x_q+x_{q'}>1/2\), then \(D_{q'}=\mu(m)D_q\) by the same pairing on \(n/(qq')>1\); if the last integer were 1 the hypotheses \(x_q,x_{q'}<1/2\) would already fail. One mark and a prime m instead give \(A+D_q=1\), a liability rather than a dividend.

With \(\psi=1\), inclusion-exclusion over the large coordinates of a below-middle subset gives \(A_\alpha=A+\sum_{l=1}^3\sum_T D_T\); the two signs on each chosen T cancel. Likewise \(P_\alpha=\mathcal P_{(L_k,U_k]}+\sum_{l=1}^3(-1)^l\sum_T P_T\). No fourth chosen label is possible. Adding (2) to R97ℓ (1) gives (1) here: \(\sum_l f_l(t)=\omega(t/\alpha)/\alpha\) up to \(t=1/2\), since for unit weights \(t f_1(t)=1\) above \(\alpha\) and \(t f_l(t)=\int_0^{t-\alpha} f_{l-1}(v)dv\) for \(l>1\), by choosing any coordinate with weight \(y_i/t\). In particular **the new constant is tied to the new test**.

## 3. Exact selected source and the actual smooth term

For fixed T on a squarefree shape,
\[
              P_T([0,\infty);x)=(-1)^l(F_T(x)-D_T(x)).                \tag{3}
\]
Use the incidence proof of R97ℓ (2). Each assigned union consists of a b-subset and two subsets in its square. Each of those two can have mass at most \(u_S/4\le1/8\). Consequently **every** label in T in the union must already be in the b-subset. Restricting unions to those containing T therefore gives (3) term by term. This is why the threshold \(1/8\) occurs; we have not simply discarded the small complementary factors.

The smooth term has true cost
\[
 \limsup_X\left|
   \left[\sum_T\psi(x[T])F_T(x)\right]_{\rm low}
    -\int_0^{1/2}8(1/2-t) f_l(t)dt\right|\ll_\psi e^{-k/80}.           \tag{4}
\]
We detail the transfer, to avoid using a conjectured law of prime factorizations.

First use logarithms \(v=\log_X\) for the labels and the residual quadratic. Sum over squarefree products Q of l distinct primes \(>X^\alpha,\ Q<\sqrt X\) dividing n, still with weight \(\psi\), but now over all n. For \(m=n/Q,\ r=1/2-v_Q\) use \(\sum_{e\mid m}\mu(e)4(r-v_e)_+^2\). By [LD12 §1](../../round89/long-divisors/riesz.md), the relevant progression modulus \(Qe\le\sqrt X\) can be treated by ordinary BV after cutting at \(\sqrt X/L^C\), \(L=\log X\), with a fixed large C. Each modulus has at most a bounded number of such Q; the top strip costs \(O_\psi((\log L)^3/L)\) by the quadratic zero and Brun–Titchmarsh. Only odd moduli contribute. In the model, sharing a prime between Q and e costs \(O(X^{-\alpha}L^{O(1)})\) by summing that prime twice with its reciprocal, so we may separate the two totients. Uniformly for \(0\le r\le1/2\),
\[
 \sum_{2\nmid e}\frac{\mu(e)}{\phi(e)}\,4(r-v_e)_+^2
             =8r\mathfrak S_2/L+O(L^{-2}).
\]
Indeed the zero, first and second moments in [LD1 (3)](../../round86/long-divisors/ledger.md) at \(X^r\) have errors smaller than every power of \(1+rL\) for the first two, and bounded second moment. The powers of r on those errors ensure uniformity even at the origin. The prime main term contributes \(L/\mathfrak S_2\), and unordered reciprocal convergence of Q gives the integral in (4).

Here is the absolute passage to low rows. Q sharing a factor with m or \(v=m/\mathrm{rad}(m)>X^{.04}\) costs a power saving by integer counting and the divisor bound as in LD12 §2. For fixed \(j=\omega(m)\), pairing at the smallest prime p of m costs \(O_j(\log_X p)\), even for powers. Fix all but one prime q in Q, and upper-sieve \(q,(Q/q)m q+h\) on the actual dyad. Its length is \(\gg X^\alpha\) if admissible, costing \(O_j(1/((Q/q)m))\) in the normalized reciprocal measure. The extra v powers cost at most \(O(j)\) by the local geometric product. Thus a tiny p has vanishing cost by LD12 (5); away from tiny primes all repetitions are negligible. On compact cuts \(\log_n\) replaces \(\log_X\) at vanishing cost, including thin label boundaries, by the same two-root argument (if a specific label is confined to a vanishing strip use a largest cofactor prime of exponent \(\gg_j1\) as free axis). The argument gives the same passage in the other direction.

For a bound uniform in j, take \(j\ge16\). Let \(p_1<p_2<p_3\) be the first three distinct primes of m, \(y_i=v_{p_i}\). For each squarefree b from the other primes, the paired third difference costs \(O(y_1y_2)\) and vanishes unless
\[
          v_b\le r\le v_b+y_1+y_2+y_3 .
\]
In \({\rm rad}(m)\) outside b, these three and the primes dividing v, the remaining exponent is at least
\(
 1/2-2(.04)-3/(j-2)-o(1)>1/6
\)
because \(v_m=1/2+r+O(1/L)\). Take its largest prime s, of exponent at least \(1/(6j)\) for X large. Fix the other \(j-4\) primes beyond the small three in order, allowing \(2^{j-4}\) assignments to b or not, the powers v (cost \(O(j)\)), and all but one prime q of Q. Now **q** has reciprocal window cost \(O(y_3)\) from the displayed strip and \(v_q\ge1/8\). Sieve \(s,(n/s)s+h\) at cost \(O(j^3)\) times the remaining reciprocal factors, by LD12 (3). The complementary \(l-1\) macro primes have bounded total harmonic cost. Just as in LD12 (4), the first three primes contribute \(O(e^{-3a})\) when \(e^{-a-1}<y_3\le e^{-a}\), and the rest contribute at most \((a+C)^{j-4}/(j-4)!\) by Mertens. This gives total \(O_\psi(j^4(2/3)^j)\) at order j, uniformly. In particular \(j>k+1-l\) costs \(O_\psi(e^{-k/80})\) in sum. Here and below \(v_b,v_m\) are exponents, whereas the unscripted v in this paragraph is the integer repetition factor.

Finally at low orders with minimum coordinate \(\le\epsilon_k\), the first difference bound \(O(2^j v_p)\) and q as free axis give
\[
 \ll_\psi j^C 2^j\sum_{p\le X^{2\epsilon_k}}\frac{v_p}{p}
       \frac{(\log(1/v_p)+C)^{j-1}}{(j-1)!}
 \ll_\psi j^C 4^j\sqrt{\epsilon_k}.
\]
Use the same \(e^{z/2}2^a\) majorant of \(z^a/a!\) and log-dyads as R97ℓ §5. Summing to k proves (4).

## 4. Resolvent with a moving empty-list atom

Write \(\psi^+(z)=\sum_{T\subseteq[i],\, |T|=l,\;\min_{r\in T}z_r>\alpha}\psi(z[T])\) for an i-vector on a slice below the middle. Thus \(|\psi^+|\ll_\psi i^3\). Set
\[
 A_i^\psi(w)=\int\psi^+(z)b(z)\,d\mu_i^\beta(z),
 \qquad u=e^{-w}/2,\quad\beta=1/2-u,\qquad
 \Phi=\int_0^{1/2}8(1/2-t)f_l(t)dt .
\]
We compute the **signed**, untruncated-in-order reference integral:
\[
 4\int_0^U\sum_{i\ge1}A_i^\psi(w)\,dw
     =(-1)^l\{\Phi-f_l(1/2)\}+O_{\alpha,\psi}(e^{-U/2}).            \tag{5}
\]
The second term is not obtained by evaluating the integrand for each fixed interior tuple.

Fix T of total t, set \(r=1/2-t>0\), and put \(b_j^T(y)=b(x[T]\oplus y)\) on vectors of total \(s<r\), including \(b_0^T\). Apply the b-recursion including its diagonal term to each \(T'\cup[j]\), \(T'\subseteq T\), and alternate with sign \((-1)^{l-|T'|}\), giving the empty source value zero. In each complementary square all extra coordinates from T are ignored by the ramp since they exceed \(1/8\). Therefore all cores missing any member of T cancel. The source \(g(z)\) is \(\Delta_z((1-2\cdot)^2-1)(0)\) even at the empty set, so
\[
 b_j^T(y)=(-1)^l\Delta_y\big(4(r-\cdot)^2-1\big)(0)
       -\sum_{E\subsetneq [j]}b_{|E|}^T(y[E])
                    \mathcal W_{(r-y_E)/4}(y[E^c]).                 \tag{6}
\]
Other coordinates \(y_i>\alpha\) are allowed. On reciprocal slices of total s the sources, with sign \((-1)^l\) removed, are the atom \(4r^2-1\) at j=0, densities \(8r-4s\) and \(4s\) at j=1 and j=2, and zero thereafter.

Use [R97k](../lead/bulk.md) (4), \(\kappa(v)=\min(16(1-e^{-v}),4)\). The following function is a **cumulative**, not a density:
\[
 A_r(v)=b_0^T+r\int_0^v\sum_{j\ge1}
          \int b_j^T(y)\,d\mu_j^{r(1-e^{-z})}(y)\,dz .
\]
Scaling the complementary list by its parent slack \(r-y_E\) gives a reciprocal density factor \(1/(r-y_E)\), exactly canceled by the Jacobian of the parent log-slack variable. The empty parent gives \(-b_0^T\int_0^v\kappa\). Thus (6) gives
\[
 A_r=(-1)^l(4r^2-1+8r^2v)-A_r*\kappa .
\]
All interchanges on bounded intervals are valid by replacing the source and convolution with their absolute majorants: the source has bounded cumulative absolute mass, and n convolution steps cost at most \((4v)^n/n!\). In particular \(A_r\) depends only on r apart from the common sign. Write \(Y=1-Y*\kappa\); this is \(A_*/4\) in R97k §4, so
\[
 \int_0^\infty e^{v/2}(|Y(v)|+|Y'(v)|)dv<\infty,\qquad
 |Y(v)|\ll e^{-v/2},\qquad \int_0^\infty Y(v)\,dv=1/4 .
\]
The derivative bound follows from \(Y'=-g*Y\) there and compact support of g; integrate from infinity for the pointwise bound. By linearity
\[
 A_r(v)=(-1)^l\left\{(4r^2-1)Y(v)+8r^2\int_0^vY(z)dz\right\}.       \tag{7}
\]

Set \(r_0=e^{-U}/2\). Disintegrate the integral in (5) according to the selected T, with \(\binom{i}{l}/i!=1/(l!(i-l)!)\); the empty extra list contributes precisely \(b_0^T/r\). This yields
\[
 4\int_0^U\sum_i A_i^\psi(w)\,dw
   =4\int_{r_0}^{1/2} f_l(1/2-r)\,A_r(\log(r/r_0))\,\frac{dr}{r}.   \tag{8}
\]
In (7) the \(8r^2\) term contributes \((-1)^l\Phi+O_\psi(\sqrt{r_0})\) by the exponential tail, and the \(4r^2\) term costs \(O_\psi(\sqrt{r_0})\). In the **negative unit atom** use \(r=r_0 e^v\), and replace \(f_l(1/2-r)\) by its left limit at \(1/2\) with error \(O_{\alpha,\psi}(\sqrt{r_0}e^{v/2})\). Indeed \(f_l\) is bounded and Lipschitz from the left near that endpoint: for \(l>1\) use \(y_i=\alpha+(t-l\alpha)z_i\) on the unit simplex with prefactor \((t-l\alpha)_+^{l-1}\); for \(l=1\) the cutoff is strictly to the left. Integrating Y gives the term \((-1)^{l+1}f_l(1/2)\). This proves (5).

## 5. Transfer to actual shapes and disposal of the small corners

Here are the precise losses when inserting the mark in [R97ℓ](../lead/annulus.md). For fixed positive core and complementary orders i,j, the absolute estimate there (3) takes an extra \(O_\psi(i^3)\). In its signed comparison (4), put the multiplier \(\psi^+\) on the **core**, not its complementary list; the same factor applies to the missing-order bound. Indeed at fixed i and finite W the full arithmetic square argument uses BV in absolute modulus norm, and its compact pullback needs only the core variables. In passing from \(\log_X\) to \(\log_n\), the discontinuities \(x_r=\alpha\) can be covered by fixed strips of arbitrarily small width: apply the same absolute estimate on compact cuts, where the strips shrink to slice-integrated measure zero, then exhaust. For a singleton core the w integral itself gives this nullity. Small-coordinate deletion for the arithmetic square has the same bounded multiplier at fixed i. This is not an arbitrary discontinuous weight on the cofactor.

Write \(P^\psi_{N,I}\) for the bracket summing \(\psi P_T(I)\) on squarefree orders \(2,\ldots,N\), **without** a least-prime cut. R97ℓ (4), (6) and R97k (8) now give
\[
 \limsup_X\left|P^\psi_{N,[0,W]}-4\int_0^W\sum_i A_i^\psi(w)dw\right|
 \ll_\psi (1+N)^5(4/3)^{1-N}e^{41W/6}.                               \tag{9}
\]
For retained i use \(i^5\le N^5\) above \(\log 2\); below it absorb \(j^2(4/3)^{j-1}\ll(7/5)^{j-1}\). For \(i\ge N\) use \(\sup i^3(4/3)^{-i}\ll(1+N)^3(4/3)^{-N}\) on that tail. With \(N=80k,\ W=U_k\) the cost is \(O_\psi(e^{-k/80})\). Removing orders \(k+2,\ldots,80k\) on \([0,L_k]\) costs the same, by (9) at both N and \(k+1\). Indeed \(80\log(4/3)>(41/6)(16/5)+1\) and \(\log(4/3)>41/150+1/80\). For orders \(\le k+1\), adding the absolute outside \(w>U_k\) costs
\[
 \ll_\psi k^5\,10^k e^{-(1-1/10-4/25)U_k}\ll_\psi e^{-k/80}
\]
by R97ℓ (7). High orders inside the annulus with a tiny coordinate cost at most
\(O_\psi(k^5(\epsilon_ke^{4U_k}+\epsilon_k^{.9}e^{3.9U_k}))\)
by R97ℓ (13), also admissible.

For the remaining low orders use (3). The smooth \(F_T\) term is covered by (4) including the deletion estimate at its end. To restrict \(D_T\) to \(\min x_i>\epsilon_k\), pair its divisors at the least cofactor prime p. On a contributing row there exists \(b\mid n/(Qp)\) with
\(\sqrt n/p\le Qb<\sqrt n\), where \(Q=\prod_{i\in T}p_i\).
One marked prime \(q\mid Q\) then costs \(O(v_p)\) in reciprocal measure, as \(v_q\ge1/8\) and the admissible interval is determined by \(Qb\in[\sqrt X/p,\sqrt{2X})\). An unmarked prime s in \(n/(Qbp)\) has exponent at least \(1/(3k)\) for k large and pays the two-root price \(O(k^3)\). Remaining marked primes cost \(O(1)\), and the other d unmarked primes contribute at most \((2\log(1/v_p)+C)^d/d!\) including choices in b. Thus R97ℓ §5 gives \(O_\psi(k^C4^k\sqrt{\epsilon_k})\) in all. Combining the transfers evaluates the left member of (8), at \(U=U_k\), as
\[
 (-1)^l\left(\Phi-\left[\sum_T\psi D_T\right]_{\rm low}\right)
     +\left[\sum_T\psi P_T((L_k,U_k])\right]_{\rm high}
\]
up to \(O_\psi(e^{-k/80})\) in limiting error. Comparison with (5) proves (2).

Finally for \(\alpha=1/8\) and \(k\) large, an allowed core of at most four entries in the annulus has exactly four, each in \([1/8-u,1/8]\). Its b is bounded by fixed order, and its reciprocal slice has volume \(O(u^3)\). R97ℓ (3) and \(\sum_j C_j(u)\le4/u\) from (10) there bound its limiting absolute total by \(O(\int_{L_k}^\infty u^3 dw)=O(e^{-3k/25})\). This proves the support assertion in §1. Both directions of h use the same argument separately. No cancellation on the unpriced composite statistic or estimate of \(B_X\) follows.
