# R12 — The large prime above the roughness cutoff carries a second square

**Paper result.** This extends [the lead's Ostmann transfer, §§3–4](../lead/ostmann-transfer.md), using its finite CRT tensor identity for **one joint sequence** and the [R2 product sieve](../../round02/repository/pascadi-upper.md). No GRH or R11 two-transform estimate is used. The numerical condition below is an obstruction under few twins, not a proved upper bound. The new frequency set is larger than the old one; their energies must not be added together.

## 1. The enlarged set and two numerical tests

Let \(a=.265\) or \(.258,\ z=X^a,\ c=1-2a,\ I=(X,2X]\) with X an integer, \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\). With \(P^-\) denoting the least prime factor, put
\[
 J(m)=1_I(m)1_{P^-(m)>z}1_{\mathbb P}(m+2),\qquad
 F(m)=\lambda(m)J(m),\quad \lambda(m)=(-1)^{\Omega(m)}.
\]
Normalize \(T=\sum J/H,\ D=\sum F/H,\ b=H^{-1}\sum_{m\in I}1_{\mathbb P}(m)1_{\mathbb P}(m+2)\). By the [R6 lower bound, (3)](../../round06/lead/rough-parity-gate.md) and the ordinary upper sieve,
\[
 T_0+o(1)\le T\ll1,\qquad T_0=.74529\ (a=.265),\quad T_0=.89994\ (a=.258).
\]
Take fixed \(A>8,\ Q=\lfloor\sqrt X/L^{A+5}\rfloor,\ W=L^6/X\) as in the lead note. Let \(\mathcal U\) be the disjoint union of arcs of half-width W about **all** reduced fractions of squarefree denominators \(X^{1/3}<d\le Q\), and put
\[
 \mathcal E_a=\frac1H\int_{\mathcal U}|\widehat F(t)|^2\,dt,\qquad
 \widehat F(t)=\sum_m F(m)e(mt).
\]
Here \(e(x)=e^{2\pi i x}\). Disjointness follows from \(2WQ^2=o(1)\). We claim the following asymptotic lower bounds (rounded down):
 
| a | if \(b=o(1)\) | if \(b\le .001\) |
|---|---:|---:|
| .265 | .00590 | .00584 |
| .258 | .00793 | .00787 |

Thus e.g. \(\mathcal E_{.265}\le .0058\) or \(\mathcal E_{.258}\le .0078\) along unbounded scales would force \(b>.001\) eventually on those scales. Neither is proved. On the smaller sets where \(P^+(d)\le z\) the lead's respective lower bounds under \(b=o(1)\) are .000622 and .000732, not the ones in the table.

## 2. A marked CRT inequality

Every allowed squarefree d is smooth at z or has exactly one prime \(q>z\), because \(2a>1/2\). For smooth k write
\[
 g(k)=\prod_{p\mid k}\frac{\nu(p)}{p-\nu(p)},\qquad
 \nu(2)=1,\quad \nu(p)=2\quad(p>2).
\]
The smooth case contributes at least \(g(d)|\widehat F(t)|^2\) at common displacement t by the lead's (5); the exact source and the weighted proof are there. For \(d=qk\), use that projection first on k, with the q-component additive phase absorbed into the weights. CRT gives all nonzero q-frequencies and all reduced k-frequencies independently. Since \(m+2\) is prime and \(q\le Q<X\), the q-residue \(-2\) is forbidden whereas 0 is allowed. Write
\[
 F_q(m)=1_{q\mid m}F(m),\qquad
 Z_q(t)=\widehat F_q(t)-\widehat F(t)/(q-1).
\]
The full reduced-numerator energy at \(d=qk\) is at least
\[
 g(k)\left\{\frac{|\widehat F(t)|^2}{q-1}
          +\frac{q(q-1)}{q-2}|Z_q(t)|^2\right\}.               \tag{1}
\]
Indeed after the first projection the q-sum is q times the sum of the squared absolute residue totals, minus the squared absolute grand total. Hold the 0-total fixed and lower bound the other \(q-2\) squares by Cauchy. Completing the square gives (1). This second, nonnegative part is the new input.

Let \(G_q=\sum_k\mu^2(k)g(k)\) over \(X^{1/3}/q<k\le Q/q,\ P^+(k)\le z\), and \(u_q=\log_X q\). Since \(Q/q<X^{1/2-a}<z\), smoothness and coprimality to q are automatic. Set
\[
 h(u)=\tfrac12\left[(1/2-u)^2-(1/3-u)_+^2\right],\qquad
 A_0=\frac{1/4-1/9}{2}-\int_a^{1/2}h(u)\,\frac{du}{u}.
\]
The convolution calculation in the lead's §3 gives, uniformly for \(z<q\le Q\),
\(G_q=(L^2/S)(h(u_q)+o(1))\), since the unrestricted squarefree sum to y is \(\log^2 y/(2S)+O(\log(2y))\) for \(y\ge1\). If the lower endpoint is below 1 it removes nothing. The leading coefficient of the combined first square is \(A_0\) in units \(L^2/S\): start with g on all squarefree d in the band and for each q change \(2/(q-2)\) to \(1/(q-1)\), a difference \(-1/q+O(q^{-2})\). Apply Mertens partial summation. No double subtraction occurs.

## 3. Summing the second square without a per-prime boundary error

Use the continuous mark
\[
 w(u)=\min\{1,((c-u)_+/.075)^2\},\quad
 I_w=\int_a^c\frac{w(u)}u\,du,\qquad
 C_w=\int_a^c\frac{w(u)^2}{u h(u)}\,du.
\]
Let \(Z(t)=\sum_{z<q\le X^c}w(u_q) Z_q(t)\), over primes q. Since \(c\le.484\), all these q are \(\le Q\) eventually and \(h(u)\) has a fixed positive lower bound here. The second squares of (1), summed with \(G_q\), are at least
\[
 \frac{|Z(t)|^2}{\displaystyle\sum_{z<q\le X^c}
       \frac{w(u_q)^2(q-2)}{G_q q(q-1)}}
 =\frac{L^2}S\left(\frac1{C_w}+o(1)\right)|Z(t)|^2.                  \tag{2}
\]
This uses Cauchy before any removal of the arc tails, then the same uniform asymptotics and Mertens. In particular one does not pay a boundary term for each q. The inverse coefficients of Z equal
\[
 F(m)\left(\sum_{\substack{q\mid m\\ q>z}}w(u_q)
                 -\sum_{q>z}\frac{w(u_q)}{q-1}\right);
\]
the parenthesis is bounded uniformly, since there are at most three such prime factors on the support and the second sum is \(I_w+o(1)\). Thus both transforms come from sequences with squared norm \(O(H)\) on I. For either transform P, integrating against the conjugate interval Dirichlet kernel gives \(P(0)\); the part outside \([-W,W]\) is \(O(\sqrt{H/W})=o(H)\), and its entire kernel has squared integral X. Hence \(\int_{-W}^W |P(t)|^2dt\ge (|P(0)|-o(H))_+^2/X\). Applying this to both squares gives
\[
 \mathcal E_a \ge A_0 D^2+\frac1{C_w}|Z(0)/H|^2-o(1).              \tag{3}
\]

## 4. A true arithmetic constraint on the second mean

At the chosen a only one, two and three factors are possible. The respective masses in H units are \(b,\ (T+D)/2,\ (T-D)/2-b\). One prime carries no mark. A two-prime product has at most one prime \(\le X^c\) since \(2c<1\), so its positive marked contribution is at most one per integer. A three-prime product has sign minus. Count its marks with multiplicity up to an \(O(\sum_{p>z}X/p^2)=o(H)\) error for squares. It contributes \(-3+\sum_{q\mid m}(1-w(u_q))\). Only q above \(X^{c-.075}\) can give a loss; there is at most one since \(2(c-.075)+a>1\). Such a q is the largest prime. The total loss divided by H has limsup at most
\[
 U_w=\frac{10}{3}\int_{c-.075}^c
 \frac{(1-w(u))\log((1-u-a)/a)}{u(1-u)}\,du.                      \tag{4}
\]
Here we use [R2 §§2–5](../../round02/repository/pascadi-upper.md) on the true three-prime product with \(m+2\) prime, residue \(-2\) for m. To see the precise application, first take any fixed subinterval of the indicated u-range. Mark the unique largest q in it; in the factorization \(m=qrs,\ r\le s\) the **small** r satisfies \(X^a<r\le(2X/q)^{1/2}\le \sqrt 2 X^{.3025}\), so only r, not q, is required as the SW axis. The remaining product has bounded multiplicity. The R2 box argument, taking boxes meeting the subinterval and then vanishing mesh, therefore gives the same \(10/3\) coefficient. For a fixed exponent u of q, the ordinary unordered two-prime cofactor density is
\[
 \int_a^{(1-u)/2}\frac{dv}{v(1-u-v)}
     =\frac{\log((1-u-a)/a)}{1-u}.
\]
The q-density is \(du/u\); uniqueness of q leaves no combinatorial factor. The endpoint \(q\le2X^c\) can add \(o(H)\) in (4) by the same outer-box argument, shrinking an upper-end strip after taking the limsup. Use nonnegative upper step functions converging to \(1-w\) to get (4). This argument does not put a large marked prime into a small-axis distribution theorem.

Consequently
\[
 Z(0)/H\le (2-I_w)D-T+3b+U_w+o(1).
\]
A final scalar Cauchy in (3) now yields
\[
 \boxed{\displaystyle
 \mathcal E_a\ \ge\
 \frac{A_0(T_0-U_w-3b)_+^2}{A_0 C_w+(2-I_w)^2}-o(1).}             \tag{5}
\]
No lower bound on D is required for this inequality. It leverages the forced weighted multiplicity of triple hits, not a cancellation conjecture.

## 5. Numerical certificate

Run **py -3 -B ostmann-q-check.py** in this directory. The [script](ostmann-q-check.py) uses exact rational endpoints, 4096 panels and outward integer rounding to \(10^{-14}\) in every integrand. For (4) it bounds the logarithm above by the first six terms of the positive atanh series with a geometric tail. On the indicated ranges \(h,w,1/u\) are nonincreasing, \(1/h\) and \(1-w\) nondecreasing, and \(1/(u(1-u))\) nonincreasing. The factors are bounded separately on each panel. Bounds (rounded out again below):

| a | \(A_0\) lower | \(I_w\) lower | \(C_w\) upper | \(U_w\) upper | (5) at 0 lower | (5) at .001 lower |
|---|---:|---:|---:|---:|---:|---:|
| .265 | .06282709 | .45955693 | 40.10112 | .06739156 | .00590138 | .00584927 |
| .258 | .06213443 | .51915963 | 51.80685 | .06860449 | .00793482 | .00787765 |

The two final columns use the script's unrounded rational bounds. The public-looking targets in §1 are lower-energy obstructions on the joint-sequence transform. A bound for \(\widehat{\lambda R_a}\,\overline{\widehat{1_{\mathbb P}}}\) on a larger or smaller arc set is not the upper bound needed here.
