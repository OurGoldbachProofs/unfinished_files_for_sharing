# R97n · The actual order tail of a divisor square away from the central parity symmetry

**Status.** Analytic estimate for both signs of the genuine translated-prime sample, not a positive lower bound for twins. No priority claim. Companion: [R97m](moment.md), [its signed tests](parity-square.md). Caps on fixed shapes enter the upper estimate only. The lower argument uses BV strictly below one half and classical lower and upper sieves, not a lower estimate for any specified number of large prime factors.

## 1. The theorem

Set \(v_d=\log_Xd,\ L=\log X,\ H=2\prod_{p>2}(1-(p-1)^{-2})X/L^2\) over primes. Fix either \(h=2\) or \(h=-2\), and put
\[
 [F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n),\quad
 R(n)=\sum_{d\mid n}\mu(d) f(v_d),\quad f(x)=\sum_{a\in\mathcal A}c_a(a-x)_+ .
\]
Here \(\mathcal A\subset(0,1)\) is finite, the coefficients are fixed real numbers, missing coefficients are zero, and \(\omega(n)\) counts distinct primes. Then for integers \(j\ge2\),
\[
        \limsup_X[1_{\omega(n)\ge j} R^2]\ll_f (2/3)^j.            \tag{1}
\]
Suppose some \(0<b<1/2\) satisfies
\[
                 \gamma=\big||c_b|-|c_{1-b}|\big|>0 .
\]
There is an integer \(C_f\) independent of j such that
\[
        \liminf_X[1_{\mu^2(n)=1,\ j+2\le\omega(n)\le j+C_f}R^2]
                    \gg_f (2/3)^j.                                \tag{2}
\]
In particular (1)–(2) hold for **every single ramp with \(a\ne1/2\)**, and for the two-slope choices of [R97m.2 §3](parity-square.md) whenever at least one noncentral kink remains. X always goes to infinity first. The constants in (2) can be very small. Its order interval cannot here be replaced by the single level j, and the estimates do not prescribe the parity of n's order.

Consequently, in the case of (2), for \(1\le\rho<3/2\), both limiting upper and lower prices of \([\rho^{\omega(n)}R^2]\) have order \((3-2\rho)^{-1}\) as \(\rho\uparrow3/2\), and at every \(\rho\ge3/2\) the price tends to infinity. Indeed for the upper assertion use [R97m (1)](moment.md) with a strictly larger, still subcritical multiplier to justify order truncation at each fixed \(\rho\), and then (1); order 1 is bounded by R97m. For the lower assertion use disjoint blocks in (2), e.g. j running through positive multiples of \(C_f+2\), sum finitely many first, and then take their number to infinity. No uniform BV theorem over growing j is invoked. In R97m (7) the available room was \(1/2-2a\); the proof here uses a different choice of labels.

## 2. A free breakpoint and a fixed order

For j positive coordinates y, put \(r=\sum y_i,\ y_S=\sum_{i\in S}y_i\) and
\[
    D_y(t)=\sum_{S\subseteq[j]}(-1)^{|S|}(t-y_S)_+,\qquad
    M_j(R_0)=\frac1{j!}\int_{r<R_0}\int_{\mathbb R}
                    |D_y(t)|^2dt\prod_{i=1}^j\frac{dy_i}{y_i}.
\]
For \(j\ge2\), \(D_y\) vanishes outside \([0,r]\), because the j-fold difference kills the affine part. Its second distributional derivative is the sum of the corresponding signed atoms. Thus
\[
 \boxed{\quad
    M_j(R_0)=\frac{R_0^3}{6\pi j!}
        \int_0^\infty\frac{\log^j(1+\xi^2)}{\xi^4}\,d\xi
    \ \sim\ \frac{R_0^3}{18\pi}(2/3)^j .\quad}                       \tag{3}
\]
The rightmost expression is also a lower bound for every \(j\ge2\). For the identity first replace the restriction on r by the weight \(e^{-r}\) on the whole cone. By Plancherel in radians and Tonelli, after factoring the j integrals one uses
\(\int_0^\infty e^{-y}|1-e^{i\xi y}|^2dy/y=\log(1+\xi^2)\).
The squared norm in t is homogeneous of degree 3 in y, whereas the radial part of log volume is \(dr/r\). The ratio of sharp to exponential radial integrals is therefore \(R_0^3/6\). For the estimate, set \(w=\log(1+\xi^2)\); the integral becomes
\[
             \tfrac12\int_0^\infty
               w^j e^{-3w/2}(1-e^{-w})^{-5/2}\,dw.
\]
Replacing the last factor by 1 gives \(j!(2/3)^j/3\). The error on \(w\le1\) is bounded for \(j\ge2\); above 1 it is \(O(j!(2/5)^j)\). This proves all assertions about (3).

A scaling argument turns the integrated value into a pointwise upper estimate. For \(0<t<1\), write
\[
 J_j(t)=\frac1{j!}\int_{r<1}|D_y(t)|^2\prod_i dy_i/y_i.
\]
For \(1/2\le v\le1\), \(v^2J_j(t)\le J_j(vt)\) by changing y to \(vy\), then enlarging the domain. Thus
\[
                 J_j(t)\le \frac{24}{7t}M_j(1) .                  \tag{4}
\]
The factor \(24/7\) is \(1/\int_{1/2}^1v^2dv\). This avoids an order-dependent Sobolev loss.

On the simplex of total 1 put \(d\mu_l^1=dx_1\cdots dx_{l-1}/(l!\prod x_i)\), with \(x_l=1-\sum_{i<l}x_i\). At \(l\ge3\), weight symmetrically by \(1=\sum x_i\) and remove the last reciprocal using symmetry. With \(y=(x_i)_{i<l}\) and \(x_l=1-r\),
\[
 \int |D_x(a)|^2d\mu_l^1
   =\frac1{(l-1)!}\int_{r<1}
      |D_y(a)-(-1)^{l-1}D_y(1-a)|^2\prod_i dy_i/y_i
   \le 2J_{l-1}(a)+2J_{l-1}(1-a).
\]
Here \(D_y(r-t)=(-1)^{l-1}D_y(t)\) follows by complementing the subsets and removing a linear function. By (3)–(4) this is \(O_a((2/3)^l)\). A fixed linear combination costs only a constant. To pass to the true sample use the fixed-order compact transfer [LD12 §3 (6)](../../round89/long-divisors/riesz.md) at \(l\ge3\) with the same constant \(3.243310\), then the exhaustion and order tightness in [R97m §2](moment.md). More precisely take the limsup at a finite range of l, then send the upper order cutoff to infinity using a multiplier \(1<\rho<3/2\); the final bound is the sum of the geometric upper estimates just proved. This proves (1). No logarithmic factors were lost in j.

## 3. An actual lower sieve with an isolated crossing

Here and in §4 write \(\mathcal B=\{\min(a,1-a):a\in\mathcal A\}\). Fix the b of (2). Choose \(\eta>0\) small enough that
\[
 b+4\eta<1/2,\quad 4\eta<b,\quad 4\eta<\min\mathcal B.
\]
Next choose \(0<R_0<\eta\) small, also less than half the distance from b to any other member of \(\mathcal B\). A final decrease, depending only on the fixed coefficients and \(\eta\), will be made below. Fix j first and \(0<\epsilon<R_0/j\). Select products \(t=p_1\cdots p_j\) of distinct primes, unordered, with \(y_i=v_{p_i}>\epsilon,\ r=v_t<R_0\), and a prime q with
\[
       b-r<z=v_q<b,\qquad X<tqm\le2X,\qquad P^-(m)>X^\eta .
\]
All weights W below are nonnegative, bounded by a fixed constant for each fixed j, and depend only on \(t,q\); we will take \(W=|D_y(b-z)|^2\). For each t and q count m with \(tqm+h\) prime. Let
\[
             \mathcal H_X(W)=\sum_{t,q}W/(tq)
\]
over the indicated t,q. First, without the extra exclusions below, the count of labelled triples weighted by W, divided by H, is at least
\[
                \frac{2\log2}{3\eta}\mathcal H_X(W)+o_X(1).       \tag{5}
\]
We spell out the sieve input. Use the usual one-dimensional lower linear sieve, as in [L1 §2](../literature/forced.md), here only with BV. For \(P(tqm+h)\) on the entire dyad and a divisibility test \(e\mid m\), the modulus is \(tqe\), and only odd e matter. Sieve by odd primes through \(X^\eta\) excluding primes dividing t (q is larger). The local density for the others is \(1/(\ell-1)\), and
\[
 \prod_{2<\ell\le X^\eta,\ \ell\nmid t}
       (1-1/(\ell-1))
      =(1+o(1))\mathfrak S_2 e^{-\gamma_{\rm E}}/(\eta L)
\]
uniformly here by Mertens, since all primes of t exceed \(X^\epsilon\); \(\gamma_{\rm E}\) denotes Euler's constant. The standard lower factor at level \(X^{3\eta}\) is \(f_{\rm lin}(3)=2e^{\gamma_{\rm E}}\log 2/3\) (one can approach 3 from below). This level is admissible: the total modulus is below \(X^{b+R_0+3\eta}\), strictly below \(X^{1/2}\). Summing the sieve remainders uses BV at the common two endpoints; each modulus has at most \(\tau^2\) choices of the divisors t and q. A fixed divisor power is harmless by Cauchy and the trivial per-modulus bound, as in R97m §4. For fixed \(\epsilon,j\) the sum of \(W/(tq)\) is bounded, and \(\phi(tq)/(tq)=1+o(1)\). The ignored primes of t dividing m, a repetition of q, and any other repeated prime on the rough side cost \(o_X(1)\) in normalized units: each gives a square divisor \(>X^{2\epsilon}\); for fixed \(\epsilon\) the label multiplicity and W are bounded. Thus (5) also holds with the requirement that n be squarefree.

We next exclude precisely the interference relevant to the ramp. Reject m if a proper divisor \(u>1\) of m has exponent, for some \(b'\in\mathcal B\), in either interval
\[
                      [b'-R_0,b'],\qquad [b'-z-R_0,b'-z].           \tag{6}
\]
The two intervals stand for subsets without and with q. The total normalized loss is at most
\[
                  C_{\eta,\mathcal B}R_0\mathcal H_X(W)+o_X(1)     \tag{7}
\]
with C independent of j, \(\epsilon\), and \(R_0\). To see this, fix \(t,q,u\), write \(m=uw\), and require \(P^-(u),P^-(w)>X^\eta\). Any proper u under consideration has \(u>X^\eta\). Since \(v_u\le1/2\), \(v_{tqu}<b+R_0+1/2<1-3\eta\). Hence \(X/(tqu)>X^{3\eta}\). The elementary two-root upper sieve on \(w,(tqu)w+h\) at any sufficiently small fixed power of \(X^\eta\) costs
\[
                    O_\eta(X/(tqu L^2)).
\]
Indeed at 2 one class is removed, at odd primes outside \(tqu\) two are removed, and the one-class correction is at most \(\prod_{\ell\mid tqu,\ell>2}(\ell-1)/(\ell-2)=1+o_X(1)\) for fixed \(\epsilon\). The same upper sieve as in [LD12 (3)](../../round89/long-divisors/riesz.md) works: sieve, for instance, through \(X^{\eta/1024}\) with Selberg level much smaller than \(X^{3\eta}\), so all rounding terms are absorbed; both candidate values exceed the sieving range. Independently, the reciprocal sum of \(X^\eta\)-rough u in each interval in (6) is \(O_\eta(R_0+1/L)\). For a direct proof cover the interval above \(X^\eta\) by \(O(R_0L+1)\) dyads; the ordinary one-root upper sieve through \(X^{\eta/1024}\) on each costs \(O_\eta(1/L)\) in reciprocal measure. These bounds hold uniformly in z. Summing first over u and then against W proves (7). In particular there is **no loss exponential in j** in this step, because the number of bad bands does not depend on j and the estimates precede the sum over t.

Fix \(R_0\) now so that \(C_{\eta,\mathcal B}R_0<\log2/(3\eta)\). The constants in the local upper bounds are uniform after the factor \(1+o_X(1)\) is bounded by 2; only how large X must be can depend on j and \(\epsilon\).

## 4. Extracting the square and counting the orders

On the retained triples, \(v_m>1-b-R_0>1/2\). For each \(b'\in\mathcal B\) evaluate the Möbius sum with coefficient \((b'-v_d)_+\) by first summing over all divisors of t. At an outer divisor \(d_0\mid qm\) this inner sum is zero unless \(v_{d_0}\in[b'-r,b']\), by the support of \(D_y\). The cases \(d_0=1,m,qm\) are impossible, and all other cases except \(d_0=q\) have been excluded by (6). The latter q is eligible only for \(b'=b\). The value for this b is exactly \(-D_y(b-z)\). For the reflected break \(1-b'\), complement all subsets on the full squarefree n; the affine part cancels since \(\omega(n)\ge2\). This gives \((-1)^{\omega(n)}\) times the value at \(b'\), up to \(O_{j,\eta}(1/L)\) since \(1<v_n\le1+(\log2)/L\). Consequently
\[
         R(n)^2\ge\gamma^2 |D_y(b-z)|^2-O_{j,\eta,f}(1/L)
\]
on every retained triple. The total unweighted number of labelled triples divided by H is \(O_{j,\eta,\epsilon}(1)\) by the same elementary two-root sieve on m for fixed t,q, so this error disappears.

The small-prime list t is recovered from n as **all** primes below \(X^\eta\), up to irrelevant endpoints. The possible q are among at most \(2/(b-R_0)\) divisors that are prime and above \(X^{b-R_0}\), by the product condition. Moreover \(1\le\omega(m)\le\lceil2/\eta\rceil\). Therefore each retained incidence costs bounded multiplicity independently of j, and n belongs to the block in (2) with \(C_f=1+\lceil2/\eta\rceil\). By (5)–(7) the left side in (2) is bounded below by a fixed positive multiple of the limit of \(\mathcal H_X(W)\) for \(W=|D_y(b-z)|^2\). By Mertens on the compact boxes, this limit is
\[
    \frac1{j!}\int_{\substack{y_i>\epsilon\\r<R_0}}
               \int_{b-r}^b |D_y(b-z)|^2\frac{dz}{z}\prod_i\frac{dy_i}{y_i}.
\]
Now let \(\epsilon\downarrow0\) at fixed j. By monotone convergence and \(1/z\ge1/b\) this is at least \(M_j(R_0)/b\) in the limit. Formula (3) proves (2).

This argument uses **all** j micro-primes of a retained integer. The occurrence of \(\rho^j\) rather than \((\rho-1)^j\) in the order sum is important: the square is that of a ramp itself, not the derivative of a ramp.

## 5. A boundary check and the signed application

For the pure middle ramp on the unit simplex, \(D_x(1/2)=0\) at every odd order above 1. At \(b=1/2\), the crossing label and the whole leftover m would both sit in the same strip; dropping m in §4 would be incorrect, and \(b+4\eta<1/2\) is impossible. The odd-only density \(1-(-1)^l\) on order l is a simple shape-model obstruction to deducing this middle lower bound just from an ordinary upper cap and short-support unlabelled Gram data: it has no high square mass at that breakpoint, yet for supports of lengths A,B with \(A+B<1\) it gives the ordinary mixed Gram by reflection in R97m (4). This is **not** a counterexample on the integers and does not exclude additional information. We do not claim (2) when the mismatch hypothesis fails.

For every choice in R97m.2 with a noncentral kink, throwing away orders \(\omega\ge j\) in \(U_X\) or \(V_X\) has absolute cost \(O_f((2/3)^j)\) in limsup, and by (2) the sum of the absolute values on that tail really is at least a constant times this scale. This does not prevent extra cancellation in the signed sum. In particular it gives no estimate of its untruncated sign and no new lower bound on \(B_X\).
